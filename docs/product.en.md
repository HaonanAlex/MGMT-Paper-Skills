# MGMT-Paper-Skills

## Practical Research Workflows for Management Scholars

MGMT-Paper-Skills is a Codex and Claude skill suite for management paper research. It organizes recurring scholarly work into reviewable skills, templates, local MCP adapters, and end-to-end examples.

It is designed for researchers who want structured help with the research process without outsourcing scholarly judgment.

## Who It Is For

- Management, strategy, organization, IS, marketing, finance, and operations researchers.
- PhD students and faculty building repeatable research workflows.
- Teams using Codex, Claude Code, Claude Desktop, or MCP clients.
- Researchers who use Python, Stata, SPSS, qualitative coding tools, and journal-specific figure/table templates.

## What It Does

| Workflow | Support |
| --- | --- |
| Idea development | Novelty/usefulness checks, idea-to-story-to-paper scaffolds. |
| Literature work | Search workflows, evidence organization, citation checks. |
| Project management | Paper boards, milestones, risk registers, weekly plans, version freezes. |
| Quantitative analysis | Stata, Python, SPSS templates and local execution bridge. |
| Qualitative analysis | Interview protocols, codebooks, Gioia structures, CAQDAS export cleaning. |
| Mixed methods | Joint displays, qual-to-quant hypotheses, mechanism interpretation. |
| Figures and tables | UTD 24 journal profiles, Nature-style checks, regression table conventions. |
| Writing and review | Chapter drafting, integrated revision, reviewer simulation, style benchmarking, presubmission packages. |

## Why It Is Different

Most AI research tools focus on chat or document drafting. MGMT-Paper-Skills focuses on the operational layer of research:

- where files live;
- how local software is called;
- how evidence becomes tables and figures;
- how workflows stay reproducible;
- how reviewer risks are surfaced before submission.

## Safety and Integrity

MGMT-Paper-Skills does not fabricate citations, datasets, empirical results, or scholarly claims. The local execution MCP uses allowlisted paths, dry-run support, audit logs, and timeout controls.

## Installation

```bash
./install.sh --dry-run --with-dev
./install.sh --with-dev
```

## Validation

```bash
python3 scripts/validate_workspace.py --run-tests
python3 scripts/validate_workspace.py --strict-release
```

## Recommended Repository Name

`MGMT-Paper-Skills`
