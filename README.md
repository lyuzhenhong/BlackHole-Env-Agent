# BlackHole-Env-Agent

> [ResearchTree](https://github.com/lyuzhenhong/ResearchTree) · [Research-Trellis](https://github.com/lyuzhenhong/Research-Trellis) · [Research-Skills](https://github.com/lyuzhenhong/Research-Skills) · **BlackHole-Env-Agent**

**A human-supervised domain research agent prototype and accumulative knowledge workflow for theoretical physics, grounded in black-hole environmental effects.**

[中文详细文档（Detailed Documentation in Chinese）](#从研究问题到可复用方法) · [Kavanagh 2020 Worked Walkthrough](examples/kavanagh2020-method-seed/README.md) · [License (MIT)](LICENSE)

## Overview

`BlackHole-Env-Agent` grew out of real theoretical-physics research on black-hole environmental effects across three parallel tracks—**EMRI with environment**, **dark-matter spikes**, and **comparable-mass black-hole mergers**—and serves as the vertical prototype toward general theoretical-physics research agents.

Instead of treating an LLM as an unconstrained autonomous physicist, this repository structures scientific work into an **evidence-gated, human-supervised loop**:

1. **Gap-driven literature triage & source extraction** (`triage` -> `source`), including an explicit visual inspection gate (`NATIVE_VISUAL_INPUT_CONFIRMED` vs. `VISUAL_AUDIT_PENDING`).
2. **Problem-driven derivation & bounded calculation targets** (`reading` -> `target`), separating low-cost execution from strong-model audit and researcher target selection.
3. **Verifiable reproduction & honest failure retention** (`reproduction`), keeping `REPAIR` and `BLOCKED` attempts traceable.
4. **Accumulative domain memory** (`memory`), promoting researcher-approved `method_card` artifacts (validated domain, assumptions, units, failure modes, provenance) into theme skills (`Skills/*/SKILL.md`) via `research_flow.cli export-method`.

### Ecosystem Role

| Layer | Repository | Focus |
| --- | --- | --- |
| Research Organization | [ResearchTree](https://github.com/lyuzhenhong/ResearchTree) | Tree-structured research memory, roadmaps, phase notes, and human decision gates |
| Task & Agent Governance | [Research-Trellis](https://github.com/lyuzhenhong/Research-Trellis) | Multi-agent task boundaries, hooks, specs, and cross-session handoffs |
| Portable Capabilities | [Research-Skills](https://github.com/lyuzhenhong/Research-Skills) | Cross-topic skills (`research-idea-check`, `research-topic-survey`, `research-tree-markdown`, writing) |
| Domain Agent Prototype | **BlackHole-Env-Agent** (this repo) | Domain-specific theoretical-physics protocols, 38-paper snapshot, theme skills, and evidence-gated CLI |

### Quick Start (Python 3.10+, Standard Library Only)

```bash
# Run the worked protocol walkthrough based on the audited Kavanagh (2020) method seed
python3 examples/kavanagh2020-method-seed/run_example.py --out runs/kavanagh2020-walkthrough

# Run the minimal synthetic protocol demo
python3 examples/demo.py --out runs/protocol-demo

# Run all 11 behavioral unit tests
python3 -m unittest discover -s tests -v
```

---

## 从研究问题到可复用方法

理论计算经常需要在不同文献之间对齐问题、近似、公式和数值方法。我将 AI 辅助研究拆成以下闭环：

```mermaid
flowchart TD
    A[研究问题与方法缺口] --> B[文献粗读与筛选 triage]
    B --> C[原文提取与视觉核对 source]
    C --> D[问题驱动精读与推导 reading]
    D --> E[研究者限定计算目标 target]
    E --> F[计算实现与审查验证 reproduction]
    F --> G[方法卡审批与领域 Skill 沉淀 memory]
    G --> A
    C -. 需修复 .-> R[记录问题并限定修复范围 REPAIR]
    F -. 需修复 .-> R
```

执行模型负责原文整理和窄范围代码初稿；审查模型与研究者核对来源、推导、单位、近似和结果。审查记录为 `PASS`、`REPAIR` 或 `BLOCKED`，研究者在 `target` 与 `memory` 节点决定研究优先级、计算目标与方法沉淀。

完整阶段、产物及职责对应关系见 [工作流总览](Workflow/README.md)。

## 已积累的主要资产

| 资产 | 内容 | 入口 |
|---|---|---|
| 领域 skills | 总入口及 EMRI、暗物质尖峰、黑洞并合三个主题的知识与方法组织 | [Skills/](Skills/README.md) |
| 科研阶段协议 | 粗读筛选、原文提取、问题驱动精读、计算验证和修复规范 | [原有协议](Workflow/README.md#原有协议与上下文) |
| 文献与方法队列 | 研究资料快照中的 38 条文献索引；原目录对应 38 份粗读笔记 | [研究索引](Research_Index.md) |
| 领域配置文件 | 解耦后的领域与主题配置模板（以黑洞环境效应为首个实例） | [domains/](domains/black-hole-environment.json) |
| 流程管理原型 | 阶段门禁、SHA-256 完整性、交接/审查校验、写入锁与 `export-method` | [research_flow/](research_flow/cli.py) |
| 真实案例演练 | 基于已核验 `Kavanagh_2020` 方法种子的全流程与 `REPAIR -> PASS` 演示 | [kavanagh2020-method-seed](examples/kavanagh2020-method-seed/README.md) |

四份领域 skill 与三份阶段协议保留自 2026-10-09 研究资料快照，原文逐字节保留并由 [Skills/SOURCES.json](Skills/SOURCES.json) 记录 SHA-256 校验值；快照边界说明见 [已有工作与当前边界](docs/已有工作与当前边界.md)。

## 流程管理原型（`research_flow.cli`）

- 按 `triage -> source -> reading -> target -> reproduction -> memory` 登记产物、交接包和审查决定，禁止跳阶段。
- 通过 `--domain-config` 支持领域配置校验，也可不传配置直接以合法主题 slug 用于其他理论物理课题。
- `source` 阶段强制检查视觉审计状态；`target` 与 `memory` 阶段强制要求 `researcher` 审批。
- `export-method` 在校验完整性与人工审批后，将 `method_card.json` 导出为可直接并入领域 `SKILL.md` 的结构化 Markdown 片段。

详细命令与参数见 [原型使用说明](docs/运行原型.md)。

## 当前边界与向一般理论物理 Agent 演进

当前 `research_flow.cli` 提供阶段状态机、证据哈希校验与方法卡导出，不自动调用大模型、自动读取论文或独立裁决物理正确性；多模型会话之间目前仍由研究者与 [Research-Trellis](https://github.com/lyuzhenhong/Research-Trellis) 协同衔接。

下一步将围绕以下路径把该垂类原型推广到一般理论物理研究：

1. 将当前手动衔接的阶段协议与执行/审查分工接入大模型 API 与可调度 Worker；
2. 连接文献检索（arXiv / INSPIRE / ADS）、符号/数值计算后端与领域方法库，保留来源与适用范围；
3. 提炼黑洞环境效应与引力波研究中的共性机制（如假设-约定对齐、误差诊断与 `method_card` 沉淀），通过独立领域配置迁移至其他理论物理方向；
4. 结合多任务轨迹持续评估来源错误率、失败恢复率、人工干预成本与 Token 效率。

## 目录导航

```text
Skills/                    原有领域 skills、目录说明与 SHA-256 来源记录
Workflow/                  工作流总览、职责分工及三主题队列快照
Literature_Notes/Skills/   粗读与精读阶段协议
Reproductions/Skills/      计算验证与修复协议
domains/                   领域-主题配置文件（可拓展至其他理论物理领域）
research_flow/             流程管理与方法卡导出 CLI
prompts/                   执行与审查协作协议提示词
templates/                 交接包、审查记录和方法卡模板
examples/                  Kavanagh 2020 真实协议演练与合成演示
tests/                     11 项流程与导出行为测试
docs/                      设计说明、运行原型及证据边界
```
