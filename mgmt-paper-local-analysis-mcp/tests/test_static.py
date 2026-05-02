from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def test_server_contains_expected_tools():
    text = (ROOT / "src/local_analysis_mcp/server.py").read_text(encoding="utf-8")
    for name in ["detect_runtimes", "run_python_script", "run_stata_do", "run_spss_syntax", "render_journal_figure"]:
        assert f"def {name}" in text


def test_pyproject_names_console_script():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "mgmt-paper-local-analysis-mcp" in text
    assert "local_analysis_mcp.__main__:main" in text


def test_run_python_script_respects_allowed_roots(tmp_path, monkeypatch):
    from local_analysis_mcp.server import run_python_script_impl

    monkeypatch.setenv("LOCAL_ANALYSIS_ALLOW_ROOTS", str(tmp_path))
    script = tmp_path / "hello.py"
    script.write_text("print('ok')\n", encoding="utf-8")

    result = run_python_script_impl(str(script), cwd=str(tmp_path))

    assert result.returncode == 0
    assert result.stdout.strip() == "ok"


def test_rejects_paths_outside_allowed_roots(tmp_path, monkeypatch):
    from local_analysis_mcp.server import run_python_script_impl

    allowed = tmp_path / "allowed"
    allowed.mkdir()
    outside = tmp_path / "outside.py"
    outside.write_text("print('no')\n", encoding="utf-8")
    monkeypatch.setenv("LOCAL_ANALYSIS_ALLOW_ROOTS", str(allowed))

    with pytest.raises(PermissionError):
        run_python_script_impl(str(outside), cwd=str(allowed), dry_run=True)


def test_audit_log_records_dry_run(tmp_path, monkeypatch):
    from local_analysis_mcp.server import run_python_script_impl

    monkeypatch.setenv("LOCAL_ANALYSIS_ALLOW_ROOTS", str(tmp_path))
    audit_log = tmp_path / "audit.jsonl"
    monkeypatch.setenv("LOCAL_ANALYSIS_AUDIT_LOG", str(audit_log))
    script = tmp_path / "hello.py"
    script.write_text("print('ok')\n", encoding="utf-8")

    result = run_python_script_impl(str(script), cwd=str(tmp_path), dry_run=True)

    assert result.stdout.startswith("DRY_RUN")
    assert '"dry_run": true' in audit_log.read_text(encoding="utf-8")


def test_run_spss_with_explicit_executable(tmp_path, monkeypatch):
    from local_analysis_mcp.server import run_spss_syntax_impl

    monkeypatch.setenv("LOCAL_ANALYSIS_ALLOW_ROOTS", str(tmp_path))
    syntax = tmp_path / "demo.sps"
    syntax.write_text("* demo.\n", encoding="utf-8")
    fake_spss = tmp_path / "fake_spss"
    fake_spss.write_text("#!/usr/bin/env sh\necho SPSS_SMOKE:$@\n", encoding="utf-8")
    fake_spss.chmod(0o755)

    result = run_spss_syntax_impl(str(syntax), cwd=str(tmp_path), spss_executable=str(fake_spss))

    assert result.returncode == 0
    assert "SPSS_SMOKE" in result.stdout


def test_render_journal_figure_smoke(tmp_path, monkeypatch):
    pytest.importorskip("matplotlib")
    from local_analysis_mcp.server import render_journal_figure_impl

    monkeypatch.setenv("LOCAL_ANALYSIS_ALLOW_ROOTS", str(tmp_path))
    output = tmp_path / "figure.pdf"
    spec = {
        "title": "Pilot effect",
        "xlabel": "Wave",
        "ylabel": "Score",
        "journal": "Management Science",
        "kind": "line",
        "series": [{"label": "Treatment", "x": [1, 2, 3], "y": [0.1, 0.3, 0.5]}],
    }

    result = render_journal_figure_impl(spec, str(output))

    assert result.returncode == 0
    assert output.is_file()
