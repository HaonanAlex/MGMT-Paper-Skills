# SPSS CLI Status

Current local check:

- `python3 mgmt-paper-spss/scripts/check_spss_cli.py`
- Result on this machine: `SPSS executable not found.`

What is solved:

- `mgmt-paper-local-analysis-mcp` can run SPSS syntax through an explicitly supplied executable path.
- The test suite includes a simulated SPSS executable smoke test, so command construction, allowlist handling, and execution plumbing are verified.
- `mgmt-paper-spss/scripts/check_spss_cli.py` gives a clear check for real IBM SPSS Statistics installations.

What still requires the user's licensed software:

- A real `.sps` execution against IBM SPSS Statistics requires a local SPSS installation and a command-line executable such as `stats`.
- Once installed, run:

```bash
python3 mgmt-paper-spss/scripts/check_spss_cli.py \
  --syntax examples/end-to-end-management-study/spss/survey_reliability_efa_regression.sps
```

or pass an explicit executable:

```bash
python3 mgmt-paper-spss/scripts/check_spss_cli.py \
  --executable "/path/to/stats" \
  --syntax examples/end-to-end-management-study/spss/survey_reliability_efa_regression.sps
```

