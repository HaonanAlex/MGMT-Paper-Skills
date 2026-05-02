# Security Policy

## Local Execution

`mgmt-paper-local-analysis-mcp` can run local Python scripts, Stata do-files, and SPSS syntax files. Treat it as a local execution bridge, not a sandbox.

Safety defaults:

- set `LOCAL_ANALYSIS_ALLOW_ROOTS`;
- use `dry_run=true` before unfamiliar commands;
- keep `LOCAL_ANALYSIS_AUDIT_LOG` enabled for research projects;
- never run scripts or data transformations from untrusted sources.

## Reporting

Please open a private security report or contact the maintainer before publishing details of a vulnerability.

Do not include secrets, tokens, proprietary datasets, licensed database extracts, or human-subject data in issues or pull requests.

