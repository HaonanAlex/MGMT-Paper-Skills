from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field


class RuntimeStatus(BaseModel):
    python: str
    stata_candidates: list[str]
    spss_candidates: list[str]
    cwd: str


class RunResult(BaseModel):
    command: list[str]
    cwd: str
    returncode: int
    stdout: str
    stderr: str


class FigureSeries(BaseModel):
    label: str
    x: list[float | str]
    y: list[float]


class FigureSpec(BaseModel):
    title: str = ""
    xlabel: str = ""
    ylabel: str = ""
    journal: str = "Management Science"
    kind: str = Field(default="line", pattern="^(line|bar|scatter)$")
    series: list[FigureSeries]


def _is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def allowed_roots() -> list[Path]:
    raw = os.environ.get("LOCAL_ANALYSIS_ALLOW_ROOTS")
    values = [item for item in raw.split(os.pathsep) if item] if raw else [os.getcwd()]
    roots = [Path(item).expanduser().resolve() for item in values]
    return sorted(dict.fromkeys(roots))


def _allowed_roots_text() -> str:
    return ", ".join(str(root) for root in allowed_roots())


def resolve_under_allowed_roots(value: str | Path, label: str, *, require_file: bool = False) -> Path:
    path = Path(value).expanduser().resolve()
    if not any(path == root or _is_relative_to(path, root) for root in allowed_roots()):
        raise PermissionError(f"{label} is outside LOCAL_ANALYSIS_ALLOW_ROOTS: {path}. Allowed roots: {_allowed_roots_text()}")
    if require_file and not path.is_file():
        raise FileNotFoundError(str(path))
    return path


def resolve_cwd(cwd: str | None) -> Path:
    if cwd:
        return resolve_under_allowed_roots(cwd, "cwd")
    current = Path(os.getcwd()).resolve()
    if any(current == root or _is_relative_to(current, root) for root in allowed_roots()):
        return current
    return allowed_roots()[0]


def resolve_output_path(output_path: str | Path) -> Path:
    out = Path(output_path).expanduser().resolve()
    if any(out == root or _is_relative_to(out, root) for root in allowed_roots()):
        return out
    raise PermissionError(f"output_path is outside LOCAL_ANALYSIS_ALLOW_ROOTS: {out}. Allowed roots: {_allowed_roots_text()}")


def clamp_timeout(timeout_seconds: int) -> int:
    max_timeout = int(os.environ.get("LOCAL_ANALYSIS_MAX_TIMEOUT", "1800"))
    return max(1, min(int(timeout_seconds), max_timeout))


def audit_command(command: list[str], cwd: Path, returncode: int, dry_run: bool) -> None:
    audit_path = os.environ.get("LOCAL_ANALYSIS_AUDIT_LOG")
    if not audit_path:
        return
    log_path = resolve_output_path(audit_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "command": command,
        "cwd": str(cwd),
        "returncode": returncode,
        "dry_run": dry_run,
    }
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def find_spss() -> list[str]:
    names = ["spss", "stats", "SPSS"]
    found = [p for name in names if (p := shutil.which(name))]
    mac_patterns = [
        "/Applications/IBM SPSS Statistics/SPSS Statistics.app/Contents/MacOS/stats",
        "/Applications/IBM SPSS Statistics 29/SPSS Statistics.app/Contents/MacOS/stats",
        "/Applications/IBM SPSS Statistics 30/SPSS Statistics.app/Contents/MacOS/stats",
    ]
    found.extend(str(Path(p)) for p in mac_patterns if Path(p).exists())
    return sorted(dict.fromkeys(found))


def find_stata() -> list[str]:
    names = [
        "stata-mp",
        "stata-se",
        "stata",
        "StataMP",
        "StataSE",
        "Stata",
    ]
    found = [p for name in names if (p := shutil.which(name))]
    mac_candidates = [
        "/Applications/Stata/StataMP.app/Contents/MacOS/stata-mp",
        "/Applications/Stata/StataSE.app/Contents/MacOS/stata-se",
        "/Applications/Stata/StataBE.app/Contents/MacOS/stata",
    ]
    found.extend(str(Path(p)) for p in mac_candidates if Path(p).exists())
    return sorted(dict.fromkeys(found))


def run_command(command: list[str], cwd: str | None, timeout_seconds: int, *, dry_run: bool = False) -> RunResult:
    workdir = resolve_cwd(cwd)
    if dry_run:
        audit_command(command, workdir, 0, True)
        return RunResult(command=command, cwd=str(workdir), returncode=0, stdout="DRY_RUN: command not executed.", stderr="")

    try:
        proc = subprocess.run(
            command,
            cwd=str(workdir),
            text=True,
            capture_output=True,
            timeout=clamp_timeout(timeout_seconds),
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        audit_command(command, workdir, 124, False)
        return RunResult(
            command=command,
            cwd=str(workdir),
            returncode=124,
            stdout=exc.stdout or "",
            stderr=f"Command timed out after {clamp_timeout(timeout_seconds)} seconds.",
        )
    audit_command(command, workdir, proc.returncode, False)
    return RunResult(
        command=command,
        cwd=str(workdir),
        returncode=proc.returncode,
        stdout=proc.stdout,
        stderr=proc.stderr,
    )


def run_python_script_impl(script_path: str, args: list[str] | None = None, cwd: str | None = None, timeout_seconds: int = 120, dry_run: bool = False) -> RunResult:
    script = resolve_under_allowed_roots(script_path, "script_path", require_file=True)
    return run_command([sys.executable, str(script), *(args or [])], cwd, timeout_seconds, dry_run=dry_run)


def run_stata_do_impl(
    do_file: str,
    args: list[str] | None = None,
    cwd: str | None = None,
    timeout_seconds: int = 600,
    stata_executable: str | None = None,
    dry_run: bool = False,
) -> RunResult:
    do_path = resolve_under_allowed_roots(do_file, "do_file", require_file=True)
    executable = stata_executable or (find_stata()[0] if find_stata() else None)
    if not executable:
        return RunResult(
            command=["stata", "-b", "do", str(do_path), *(args or [])],
            cwd=str(resolve_cwd(cwd)),
            returncode=127,
            stdout="",
            stderr="Stata executable not found. Install Stata CLI or pass stata_executable.",
        )
    return run_command([executable, "-b", "do", str(do_path), *(args or [])], cwd, timeout_seconds, dry_run=dry_run)


def run_spss_syntax_impl(
    syntax_file: str,
    cwd: str | None = None,
    timeout_seconds: int = 600,
    spss_executable: str | None = None,
    dry_run: bool = False,
) -> RunResult:
    syntax_path = resolve_under_allowed_roots(syntax_file, "syntax_file", require_file=True)
    executable = spss_executable or (find_spss()[0] if find_spss() else None)
    if not executable:
        return RunResult(
            command=["spss", "-f", str(syntax_path)],
            cwd=str(resolve_cwd(cwd)),
            returncode=127,
            stdout="",
            stderr="SPSS executable not found. Install IBM SPSS Statistics CLI or pass spss_executable.",
        )
    return run_command([executable, "-f", str(syntax_path)], cwd, timeout_seconds, dry_run=dry_run)


def render_journal_figure_impl(spec: dict[str, Any], output_path: str, dry_run: bool = False) -> RunResult:
    parsed = FigureSpec.model_validate(spec)
    out = resolve_output_path(output_path)
    if dry_run:
        return RunResult(command=["render_journal_figure"], cwd=str(resolve_cwd(None)), returncode=0, stdout=f"DRY_RUN: would write {out}", stderr="")
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        import matplotlib.pyplot as plt
    except Exception as exc:  # pragma: no cover - depends on optional dependency
        return RunResult(command=["matplotlib"], cwd=str(resolve_cwd(None)), returncode=1, stdout="", stderr=str(exc))

    style = {
        "Management Science": {"figsize": (3.4, 2.4), "font": "Times New Roman"},
        "Journal of Finance": {"figsize": (3.3, 2.35), "font": "Times New Roman"},
        "Nature": {"figsize": (3.5, 2.5), "font": "Arial"},
        "管理世界": {"figsize": (3.4, 2.45), "font": "Songti SC"},
    }.get(parsed.journal, {"figsize": (3.4, 2.4), "font": "Times New Roman"})
    plt.rcParams.update({
        "font.family": style["font"],
        "axes.linewidth": 0.8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })
    fig, ax = plt.subplots(figsize=style["figsize"])
    for item in parsed.series:
        if parsed.kind == "bar":
            ax.bar(item.x, item.y, label=item.label, alpha=0.85)
        elif parsed.kind == "scatter":
            ax.scatter(item.x, item.y, label=item.label, s=22)
        else:
            ax.plot(item.x, item.y, marker="o", linewidth=1.2, label=item.label)
    ax.set_title(parsed.title, fontsize=9)
    ax.set_xlabel(parsed.xlabel, fontsize=8)
    ax.set_ylabel(parsed.ylabel, fontsize=8)
    ax.tick_params(labelsize=7)
    if len(parsed.series) > 1:
        ax.legend(frameon=False, fontsize=7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return RunResult(command=["render_journal_figure"], cwd=str(resolve_cwd(None)), returncode=0, stdout=str(out), stderr="")


def build_server() -> FastMCP:
    mcp = FastMCP("mgmt-paper-local-analysis-mcp")

    @mcp.tool()
    def detect_runtimes() -> RuntimeStatus:
        """Detect local Python, Stata, and SPSS command-line executables."""

        return RuntimeStatus(python=sys.executable, stata_candidates=find_stata(), spss_candidates=find_spss(), cwd=os.getcwd())

    @mcp.tool()
    def run_python_script(
        script_path: str,
        args: list[str] | None = None,
        cwd: str | None = None,
        timeout_seconds: int = 120,
        dry_run: bool = False,
    ) -> RunResult:
        """Run an existing trusted Python script and return stdout/stderr."""

        return run_python_script_impl(script_path, args, cwd, timeout_seconds, dry_run)

    @mcp.tool()
    def run_stata_do(
        do_file: str,
        args: list[str] | None = None,
        cwd: str | None = None,
        timeout_seconds: int = 600,
        stata_executable: str | None = None,
        dry_run: bool = False,
    ) -> RunResult:
        """Run a trusted Stata do-file when Stata is available on this machine."""

        return run_stata_do_impl(do_file, args, cwd, timeout_seconds, stata_executable, dry_run)

    @mcp.tool()
    def run_spss_syntax(
        syntax_file: str,
        cwd: str | None = None,
        timeout_seconds: int = 600,
        spss_executable: str | None = None,
        dry_run: bool = False,
    ) -> RunResult:
        """Run a trusted SPSS syntax file when SPSS Statistics is available."""

        return run_spss_syntax_impl(syntax_file, cwd, timeout_seconds, spss_executable, dry_run)


    @mcp.tool()
    def render_journal_figure(spec: dict[str, Any], output_path: str, dry_run: bool = False) -> RunResult:
        """Render a simple journal-style PDF figure using local matplotlib."""

        return render_journal_figure_impl(spec, output_path, dry_run)

    return mcp


def main() -> None:
    build_server().run()
