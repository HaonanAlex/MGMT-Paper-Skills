#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python 3.10 fallback
    tomllib = None  # type: ignore[assignment]


ROOT = Path(__file__).resolve().parents[1]
LEGACY_TERMS = [
    "THUHaonan",
    "Research-Claw",
    "wentorai/Research-Claw",
    "154/154",
    "科研龙虾",
    "ScholarCraft",
    "研几工坊",
    "MGMT Research Agent Kit",
    "MGMT Agent Workbench",
    "管研智序 Agent",
    "mgmt-agent-workbench",
    "mgmt-research-agent-kit",
    "ResearchOps Kit",
    "研序工坊",
    "guanyan-agent-kit",
    "causal-inference-cn",
    "csmar-cleaning-cn",
    "econ-charts-cn",
    "econ-tables-cn",
    "econ-writing-cn",
    "grant-application-cn",
    "journal-figure-studio-cn",
    "mixed-methods-cn",
    "nsfc-application-skill",
    "publication-figure-cn",
    "qualitative-analysis-cn",
    "research-diagram-cn",
    "spss-analysis-cn",
]
IGNORED_DIRS = {".git", ".venv", ".pytest_cache", "__pycache__", ".monorepo-backup", "build"}
_PYTEST_PYTHON: str | None = None


@dataclass
class ValidationReport:
    root: str = str(ROOT)
    skills: int = 0
    mcp_projects: int = 0
    tests_run: int = 0
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return not self.errors

    def as_dict(self) -> dict[str, object]:
        return {
            "root": self.root,
            "skills": self.skills,
            "mcp_projects": self.mcp_projects,
            "tests_run": self.tests_run,
            "passed": self.passed,
            "errors": self.errors,
            "warnings": self.warnings,
        }


def check_skill(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    if not text.startswith("---\n"):
        errors.append(f"{rel} missing frontmatter")
        return errors, warnings
    front = text.split("---", 2)[1]
    if "name:" not in front:
        errors.append(f"{rel} missing name")
    if "description:" not in front:
        errors.append(f"{rel} missing description")
    if len(front) > 2000:
        warnings.append(f"{rel} frontmatter is large; consider moving detail into references")
    if not (path.parent / "README.md").exists() and not (path.parent / "references").exists():
        warnings.append(f"{path.parent.relative_to(ROOT)} has no README.md or references/")
    return errors, warnings


def check_pyproject(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    rel = path.relative_to(ROOT)
    if tomllib is None:
        text = path.read_text(encoding="utf-8")
        for token in ["[project]", "name =", "version =", "requires-python"]:
            if token not in text:
                errors.append(f"{rel} missing {token}")
        return errors, warnings
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        return [f"{rel} invalid TOML: {exc}"], warnings
    project = data.get("project", {})
    for token in ["name", "version", "requires-python"]:
        if token not in project:
            errors.append(f"{rel} missing project.{token}")
    if "scripts" not in project and "mcp" in str(project.get("name", "")):
        warnings.append(f"{rel} has no console script")
    return errors, warnings


def check_expected_files() -> list[str]:
    expected = [
        ".gitignore",
        "README.md",
        "BRANDING.md",
        "install.sh",
        "scripts/generate_mcp_config.py",
        "scripts/prepare_monorepo.py",
        "mgmt-paper-local-analysis-mcp/pyproject.toml",
        "mgmt-paper-local-analysis-mcp/src/local_analysis_mcp/server.py",
        "mgmt-paper-nsfc-mcp/pyproject.toml",
        "mgmt-paper-cn-academic-search-mcp/pyproject.toml",
        "mgmt-paper-cn-finance-data-mcp/pyproject.toml",
        "mgmt-paper-research-visuals-mcp/pyproject.toml",
        "mgmt-paper-manuscript-package/SKILL.md",
        "mgmt-paper-manuscript-package/templates/presubmission_package_checklist.md",
        "mgmt-paper-project-management/SKILL.md",
        "mgmt-paper-project-management/templates/project_board.md",
        "mgmt-paper-reviewer-simulation/SKILL.md",
        "mgmt-paper-reviewer-simulation/templates/reviewer_report.md",
        "mgmt-paper-style-benchmark/SKILL.md",
        "mgmt-paper-style-benchmark/templates/style_benchmark_matrix.md",
        "mgmt-paper-journal-figures/SKILL.md",
        "mgmt-paper-journal-figures/templates/python/journal_figure.py",
        "mgmt-paper-charts/references/journal-styles.md",
        "mgmt-paper-charts/templates/python/event_study.py",
        "mgmt-paper-charts/templates/stata/eventdd.do",
        "mgmt-paper-tables/references/journal-formats.md",
        "mgmt-paper-tables/templates/python/linearmodels_table.py",
        "mgmt-paper-tables/templates/stata/multi_model.do",
        "mgmt-paper-qualitative/scripts/clean_caqdas_export.py",
        "mgmt-paper-qualitative/templates/gioia_data_structure.md",
        "mgmt-paper-qualitative/SKILL.md",
        "mgmt-paper-spss/templates/spss/survey_reliability_factor.sps",
        "mgmt-paper-spss/SKILL.md",
        "mgmt-paper-mixed-methods/SKILL.md",
        "examples/end-to-end-management-study/README.md",
    ]
    return [f"missing {item}" for item in expected if not (ROOT / item).exists()]


def iter_project_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if any(part in IGNORED_DIRS for part in path.relative_to(ROOT).parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def check_legacy_terms() -> list[str]:
    warnings: list[str] = []
    for path in iter_project_files():
        if path.relative_to(ROOT) == Path("scripts/validate_workspace.py"):
            continue
        if path.suffix.lower() not in {".md", ".toml", ".py", ".json", ".txt"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for term in LEGACY_TERMS:
            if term in text:
                warnings.append(f"{path.relative_to(ROOT)} contains legacy term: {term}")
                break
    return warnings


def check_release_hygiene(strict_release: bool) -> list[str]:
    warnings: list[str] = []
    if not strict_release:
        return warnings
    for pattern in [".venv", ".pytest_cache", "__pycache__"]:
        hits = [p.relative_to(ROOT) for p in ROOT.glob(f"*/{pattern}")]
        tracked_risk = [hit for hit in hits if not is_git_ignored(ROOT / hit)]
        if tracked_risk:
            warnings.append(f"release hygiene: {pattern} directories present ({len(hits)})")
    nested_git = [p.relative_to(ROOT) for p in ROOT.glob("*/.git")]
    if nested_git:
        warnings.append(f"nested git directories present ({len(nested_git)}); run scripts/prepare_monorepo.py after backing up")
    if not (ROOT / ".git").exists():
        warnings.append("root .git is missing; run scripts/prepare_monorepo.py --init-root --yes before release")
    return warnings


def is_git_ignored(path: Path) -> bool:
    if not (ROOT / ".git").exists():
        return False
    proc = subprocess.run(["git", "check-ignore", "-q", str(path)], cwd=ROOT, check=False)
    return proc.returncode == 0


def has_pytest(python: str) -> bool:
    proc = subprocess.run([python, "-c", "import pytest"], text=True, capture_output=True, check=False)
    return proc.returncode == 0


def fallback_pytest_python() -> str:
    global _PYTEST_PYTHON
    if _PYTEST_PYTHON:
        return _PYTEST_PYTHON
    candidates = [
        sys.executable,
        shutil.which("python3"),
        shutil.which("python"),
        "/opt/anaconda3/bin/python3",
        "/opt/anaconda3/bin/python",
    ]
    seen: set[str] = set()
    for candidate in candidates:
        if not candidate or candidate in seen:
            continue
        seen.add(candidate)
        if Path(candidate).exists() and has_pytest(candidate):
            _PYTEST_PYTHON = candidate
            return candidate
    _PYTEST_PYTHON = sys.executable
    return _PYTEST_PYTHON


def python_for(module: Path) -> str:
    candidate = module / ".venv" / "bin" / "python"
    if candidate.exists() and has_pytest(str(candidate)):
        return str(candidate)
    return fallback_pytest_python()


def run_tests(report: ValidationReport) -> None:
    for tests_dir in sorted(ROOT.glob("*/tests")):
        module = tests_dir.parent
        command = [python_for(module), "-m", "pytest", "-q", "-p", "no:cacheprovider"]
        env = os.environ.copy()
        src = module / "src"
        if src.exists():
            existing = env.get("PYTHONPATH", "")
            env["PYTHONPATH"] = str(src) if not existing else f"{src}{os.pathsep}{existing}"
        proc = subprocess.run(command, cwd=module, env=env, text=True, capture_output=True, check=False)
        report.tests_run += 1
        if proc.returncode != 0:
            report.errors.append(f"{module.name} tests failed:\n{proc.stdout}\n{proc.stderr}".strip())


def build_report(run_all_tests: bool, strict_release: bool) -> ValidationReport:
    report = ValidationReport()
    skill_paths = sorted(ROOT.glob("*/SKILL.md"))
    pyprojects = sorted(ROOT.glob("*/pyproject.toml"))
    report.skills = len(skill_paths)
    report.mcp_projects = len(pyprojects)

    for path in skill_paths:
        errors, warnings = check_skill(path)
        report.errors.extend(errors)
        report.warnings.extend(warnings)
    for path in pyprojects:
        errors, warnings = check_pyproject(path)
        report.errors.extend(errors)
        report.warnings.extend(warnings)
    report.errors.extend(check_expected_files())
    report.warnings.extend(check_legacy_terms())
    report.warnings.extend(check_release_hygiene(strict_release))
    if run_all_tests:
        run_tests(report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate MGMT-Paper-Skills workspace.")
    parser.add_argument("--run-tests", action="store_true", help="Run every module test suite.")
    parser.add_argument("--strict-release", action="store_true", help="Warn about local caches, virtual environments, and nested release artifacts.")
    args = parser.parse_args()

    report = build_report(args.run_tests, args.strict_release)
    print(json.dumps(report.as_dict(), ensure_ascii=False, indent=2))
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
