---
name: mgmt-paper-qualitative
description: 面向管理学、组织研究、战略、创业、信息系统和社会科学的定性/质性研究 Skill。覆盖研究问题判断、案例选择、访谈提纲、田野笔记、扎根理论、Gioia 方法、主题分析、过程研究、跨案例比较、编码本、证据链、NVivo/MAXQDA/ATLAS.ti 工作流、质性结果写作和审稿风险。当用户需要设计、执行、编码或写作定性研究时调用。
tags: [qualitative, gioia, grounded-theory, interviews, case-study, process-research, nvivo, maxqda, atlas-ti, management]
version: 0.1.0
author: MGMT-Paper-Skills Contributors
license: Apache-2.0
display_name: "MGMT - Paper - Qualitative"
---

# MGMT - Paper - Qualitative — 定性研究与质性分析 Skill

## 核心原则

定性研究不是“访谈若干人然后摘几句话”。它需要清楚的理论问题、样本选择逻辑、资料来源、编码过程、证据链和可审查的理论建构。

## 适用场景

- 管理学案例研究。
- 组织变革过程研究。
- 创业、战略、IS、OB 的访谈研究。
- Gioia 方法和数据结构图。
- 扎根理论开放/主轴/选择性编码。
- 主题分析和跨案例比较。
- NVivo、MAXQDA、ATLAS.ti 项目规划。

## 工作流

1. 先判断问题类型。
   - `How/why` 过程问题适合定性或混合方法。
   - 新现象、新机制、新构念适合探索性定性研究。
   - 成熟假设验证不应伪装成定性理论建构。
2. 读取 `references/qualitative-workflow.md`。
3. 产出研究设计。
   - 案例选择逻辑。
   - 访谈对象和抽样策略。
   - 访谈提纲。
   - 资料来源和三角验证。
4. 产出分析框架。
   - 编码本。
   - 一阶概念、二阶主题、聚合维度。
   - 证据表。
   - 负例和替代解释。
5. 产出写作材料。
   - 方法段落。
   - 数据结构图。
   - 代表性引文表。
   - 过程模型或机制图。
   - 审稿风险清单。

## 软件工作流

- NVivo/MAXQDA/ATLAS.ti：适合访谈、文档、备忘录、编码查询。
- Python：适合文本预处理、元数据整理、代码本版本化、引文抽样。
- Excel/CSV：适合轻量编码矩阵和证据表。

## 软件导入导出

- 若用户从 NVivo/MAXQDA/ATLAS.ti 导出 CSV，先用 `scripts/clean_caqdas_export.py` 统一列名。
- 标准输出列为 `source, participant, code, excerpt, memo`。
- 再基于清洗后的 CSV 生成证据表、Gioia 数据结构和结果段落。

## 输出

返回：

1. 定性研究设计是否匹配问题。
2. 案例/样本选择逻辑。
3. 访谈提纲或资料收集计划。
4. 编码方案和代码本。
5. Gioia/主题/过程模型输出模板。
6. 软件落地步骤。
7. 顶刊审稿风险和补强建议。
