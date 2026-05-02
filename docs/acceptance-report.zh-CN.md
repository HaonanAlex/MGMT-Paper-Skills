# 验收报告：MGMT-Paper-Skills / 管研智序 Skills

## 当前优点

- 已经覆盖中文科研常见场景：写作、基金申请、NSFC、中文学术检索、Wind/Choice/iFinD/Tushare、CSMAR 清洗、因果推断、图表、研究图。
- `mgmt-paper-publication-figures` 和 `mgmt-paper-diagrams` 有可运行模板与测试，是目前最成熟的技能模块。
- 5 个 MCP 项目已统一为 `MGMT - Paper - ... MCP` 风格：本地分析、NSFC、中文学术检索、中国金融数据、研究视觉生成。

## 主要缺口

- 商业数据终端、CNKI/Wanfang/CQVIP 和商业图像模型仍依赖用户自己的账号、机构权限或 API key。
- Stata/SPSS 真机执行依赖用户本机已安装对应命令行入口。
- 项目仍需持续积累真实论文案例、期刊模板和更完整的端到端演示。

## 本轮更新

- 增加根目录 `README.md`，当前公开名称已更新为 `MGMT-Paper-Skills / 管研智序 Skills`。
- 增加 `BRANDING.md`，给出中英文命名、标题与克制文案规范。
- 增加 `mgmt-paper-local-analysis-mcp`，用于检测本地 Python/Stata、运行 Python 脚本、运行 Stata do-file、生成期刊风格图。
- 增加 `mgmt-paper-journal-figures`，用于期刊特定图表风格、Nature 级图表质量门、Python 模板。
- 补齐 `mgmt-paper-charts` 和 `mgmt-paper-tables` 缺失的 references/templates。
- 增加根目录 `scripts/validate_workspace.py`，用于结构验收。

## 剩余风险

- Stata 自动调用依赖用户本机已安装 Stata，并且命令行可用。
- Nature 级图表不是“风格滤镜”，还需要真实数据、合理图型和作者判断。
- MCP 能运行本地脚本，因此必须只运行研究者信任的脚本和工作目录。
## SPSS 与定性研究补充

本轮新增 `mgmt-paper-spss` 与 `mgmt-paper-qualitative`：

- `mgmt-paper-spss` 提供问卷、实验、信度、因子、回归、中介、调节、Logistic 回归等 SPSS `.sps` 模板，并要求保留语法文件以保证可复现。
- `mgmt-paper-qualitative` 提供定性研究问题判断、案例选择、访谈提纲、编码本、Gioia 数据结构、证据表和 NVivo/MAXQDA/ATLAS.ti 工作流。
- `mgmt-paper-local-analysis-mcp` 已扩展到 SPSS：可检测本机 SPSS 命令行，并运行可信 `.sps` 文件。

## 本轮发布化更新

- 根目录已初始化为 monorepo；原子项目 `.git` 元数据已移动到 `.monorepo-backup/`，避免发布时形成嵌套仓库。
- 增加 `install.sh`，可把所有 skills 同步到 Codex/Claude，并生成 MCP 配置片段。
- 增强 `scripts/validate_workspace.py`，支持 `--run-tests` 全量测试，并报告旧口径、缓存目录和发布卫生风险。
- `mgmt-paper-local-analysis-mcp` 增加 `LOCAL_ANALYSIS_ALLOW_ROOTS`、`LOCAL_ANALYSIS_AUDIT_LOG`、`dry_run` 和超时上限，降低本地执行风险。
- 增加 `mgmt-paper-mixed-methods`，覆盖定性发现到量化假设、量化结果回到机制解释、joint display 和 idea-to-story-to-paper。
- 增加 `examples/end-to-end-management-study/`，串起问卷数据、SPSS 语法、Python 期刊图、访谈编码清洗和结果段写作。

## 本轮收口

- README 增加工作流 SVG 展示图，降低首次访问理解成本。
- 期刊图表 profiles 扩展到 UTD 24 本期刊，并额外保留 Nature 与中文期刊 profile。
- `journal_figure.py` 增加 AMJ、ASQ、Organization Science、SMJ 等管理学核心期刊 profile，并在缺少 matplotlib 时生成 SVG 预览。
- SPSS 真机问题已拆成两层：本机未检测到 IBM SPSS CLI；代码层已用模拟可执行文件测试 `run_spss_syntax` 管线，真实 SPSS 安装后可直接用 `docs/spss-cli-status.md` 的命令验收。

## 品牌重构

- 旧的占位名称已替换为 `MGMT-Paper-Skills / 管研智序 Skills`。
- 新名更务实、更适合 GitHub 搜索，也更准确地表达“科研流程工程化”的定位。
- README、产品说明页、GitHub profile、CITATION、展示 SVG 和发布指南已同步更新为中英文双语表达。
- MCP 项目名称已统一为 `MGMT - Paper - Local Analysis MCP`、`MGMT - Paper - NSFC MCP`、`MGMT - Paper - CN Academic Search MCP`、`MGMT - Paper - CN Finance Data MCP`、`MGMT - Paper - Research Visuals MCP`。
