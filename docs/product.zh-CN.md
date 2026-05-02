# 管研智序 Skills

## 面向管理学论文研究的实用 Skills 套件

管研智序 Skills 是一套面向 Codex 与 Claude 的管理学论文研究技能套件。它把科研中反复出现、又容易出错的动作整理成可复用的 skills、模板、本地 MCP 适配器和端到端示例。

它不是“论文生成器”，也不承诺“自动顶刊”。它更像一个科研工作台：帮助研究者把选题、文献、数据、分析、图表、写作和审稿自查做得更有序、更可复现、更容易检查。

## 适合谁

- 管理学、组织行为、战略、信息系统、营销、金融、运营方向研究者。
- 希望建立稳定科研流程的博士生、青年教师和研究团队。
- 同时使用 Codex、Claude Code、Claude Desktop 或 MCP 客户端的用户。
- 需要串联 Python、Stata、SPSS、定性分析软件和期刊格式模板的研究者。

## 能做什么

| 研究环节 | 支持内容 |
| --- | --- |
| 选题构思 | novelty/usefulness 检查，idea-to-story-to-paper 框架。 |
| 文献工作 | 检索流程、证据整理、引用检查。 |
| 项目管理 | 项目看板、里程碑、风险登记、周计划、版本冻结。 |
| 定量分析 | Stata、Python、SPSS 模板与本地执行桥接。 |
| 定性分析 | 访谈提纲、编码本、Gioia 数据结构、NVivo/MAXQDA/ATLAS.ti 导出清洗。 |
| 混合方法 | joint display、定性发现转量化假设、量化结果回到机制解释。 |
| 图表排版 | UTD 24 期刊 profile、Nature 风格检查、回归表规范。 |
| 写作审稿 | 章节撰写、整合修订、顶刊审稿模拟、风格 benchmark、预投稿 package。 |

## 为什么不是普通 AI 写作工具

多数 AI 工具停留在“对话”和“润色”。管研智序 Skills 关注的是科研操作层：

- 文件如何组织；
- 本地软件如何调用；
- 证据如何变成表格和图形；
- 流程如何复现；
- 投稿前哪些地方会被审稿人质疑。

## 安全与边界

管研智序 Skills 不伪造引用、数据、实证结果或学术主张。本地执行 MCP 使用允许目录、dry-run、审计日志和超时控制，帮助研究者降低误执行风险。

## 安装

```bash
./install.sh --dry-run --with-dev
./install.sh --with-dev
```

## 验证

```bash
python3 scripts/validate_workspace.py --run-tests
python3 scripts/validate_workspace.py --strict-release
```

## 推荐 GitHub 仓库名

`MGMT-Paper-Skills`
