# MGMT - Paper - Local Analysis MCP

Package: `mgmt-paper-local-analysis-mcp`

Safety-scoped local MCP bridge for trusted Python, Stata, SPSS, and journal-figure workflows.

It exposes a small set of tools:

- `detect_runtimes()`: locate Python and likely Stata/SPSS command-line executables.
- `run_python_script(script_path, args, cwd, timeout_seconds, dry_run)`: run an existing Python script and return stdout/stderr.
- `run_stata_do(do_file, args, cwd, timeout_seconds, stata_executable, dry_run)`: run an existing Stata `.do` file if Stata is installed.
- `run_spss_syntax(syntax_file, cwd, timeout_seconds, spss_executable, dry_run)`: run an existing SPSS `.sps` file if SPSS is installed.
- `render_journal_figure(spec, output_path, dry_run)`: render a simple journal-style figure from a JSON-like spec.

## Safety

This server runs local code. Only point it at scripts and data you trust. It does not invent analyses; it executes existing analysis files and returns logs.

Recommended environment variables:

```bash
export LOCAL_ANALYSIS_ALLOW_ROOTS="/path/to/your/research/project"
export LOCAL_ANALYSIS_AUDIT_LOG="/path/to/your/research/project/local-analysis-audit.jsonl"
export LOCAL_ANALYSIS_MAX_TIMEOUT=1800
```

All script paths, working directories, and figure output paths must stay under `LOCAL_ANALYSIS_ALLOW_ROOTS`. Use `dry_run=true` before executing unfamiliar scripts.

## Claude Desktop

```json
{
  "mcpServers": {
    "mgmt-paper-local-analysis-mcp": {
      "command": "python3",
      "args": ["-m", "local_analysis_mcp"],
      "env": {
        "LOCAL_ANALYSIS_ALLOW_ROOTS": "/path/to/your/research/project",
        "LOCAL_ANALYSIS_AUDIT_LOG": "/path/to/your/research/project/local-analysis-audit.jsonl"
      }
    }
  }
}
```
