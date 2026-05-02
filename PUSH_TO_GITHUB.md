# GitHub Release Guide

Public name: **MGMT-Paper-Skills / 管研智序 Skills**.

This repository should be released as a single monorepo after local validation passes.

## 1. Prepare the Monorepo

Preview changes:

```bash
python3 scripts/prepare_monorepo.py --init-root --archive-nested-git
```

Apply changes:

```bash
python3 scripts/prepare_monorepo.py --init-root --archive-nested-git --yes
```

The script initializes root git metadata and moves child `.git` folders into `.monorepo-backup/<timestamp>/` so the modules become normal monorepo folders.

## 2. Validate

```bash
python3 scripts/validate_workspace.py --run-tests
```

Current local baseline after this update:

- Root structural validation: passing.
- Full module tests: 22 suites passing on this machine.
- Stata CLI detected on this machine.
- SPSS CLI not detected on this machine; run `mgmt-paper-spss/scripts/check_spss_cli.py` after installing or locating SPSS.

## 3. Install Smoke Test

```bash
./install.sh --dry-run --with-dev
./install.sh --with-dev
```

Review generated MCP snippet:

```bash
cat build/mcp/claude_desktop_config.generated.json
```

Do not commit generated virtual environments, caches, outputs, or `.monorepo-backup/`.

## 4. Suggested Repository Description

English:

> Practical Codex/Claude workflows and local MCP adapters for management research: literature, data cleaning, Stata/SPSS/Python analysis, qualitative coding, mixed methods, figures, tables, writing, and submission checks.

中文：

> 一套面向管理学科研的实用 Codex/Claude 科研工作台与本地 MCP 适配器，覆盖文献、数据清洗、Stata/SPSS/Python 分析、定性编码、混合方法、图表、写作与投稿检查。

## 5. Release Checklist

- [ ] Root repo initialized.
- [ ] Nested child `.git` folders archived.
- [ ] `python3 scripts/validate_workspace.py --run-tests` passes.
- [ ] `./install.sh --dry-run --with-dev` succeeds.
- [ ] `examples/end-to-end-management-study/` demo runs through Python and qualitative export steps.
- [ ] SPSS smoke test recorded if SPSS is installed.
- [ ] No `.venv`, `.pytest_cache`, `__pycache__`, `outputs`, or `.monorepo-backup` committed.
- [ ] README avoids overclaiming and keeps the human scholar in the loop.
