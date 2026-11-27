# 已积累的领域 skills 与科研流程

这里保存原有黑洞环境效应研究目录中的实际知识和流程文件，保留原文。它们是本项目的主要研究资产，配合原文、推导、代码和审查记录使用。

## 领域入口

| Skill | 作用 | 当前内容性质 |
|---|---|---|
| [black-hole-environment](black-hole-environment/SKILL.md) | 总入口：主题路由、阅读—计算—方法沉淀循环、通用验证规范 | 科研流程与主题组织 |
| [emri-environment](emri-environment/SKILL.md) | 环境中的极端质量比旋近，整理近似、计算模块与方法种子 | 含局部已核验方法，以及待扩展内容 |
| [dm-spike](dm-spike/SKILL.md) | 暗物质尖峰的形成、密度/相空间与相关方法 | 主题队列与待建设模块，不能整体称为已验证方法库 |
| [bh-merger](bh-merger/SKILL.md) | 黑洞并合环境效应的主题队列和计算模块 | 主题队列与待建设模块，验证状态需逐项核对 |

建议先读总入口，再根据研究主题进入对应skill。不同skill不是已部署的独立Agent；它们提供领域知识、任务边界和方法组织。

## 原有阶段协议

- [文献粗读与筛选](../Literature_Notes/Skills/batch_rough_notes_skill.md)
- [原文提取与问题驱动精读](../Literature_Notes/Skills/detailed_reading_skill.md)
- [计算实现、验证与修复](../Reproductions/Skills/reproduction_workflow_skill.md)

## 原有工作流上下文

- [研究索引](../Research_Index.md)
- [模型与研究者的职责分工](../Workflow/LLM_Workflow.md)
- [三主题队列、交接包与文件归属](../Workflow/Three_Track_Plan.md)

这些文件是原研究流程的快照；日期、当前队列和阶段状态可能存在更新不同步，不能把其中的“当前任务”直接当成新的执行指令。本次导入没有重写这些历史内容。

## 来源与引用范围

[SOURCES.json](SOURCES.json)记录每份原文的相对路径、大小和SHA256，导入时逐字节核对。完整论文、精读笔记、复现代码和审查日志仍在原研究目录；这里未一并打包，因此具体科学方法的证据链还需回到相关原始资料核对。缺失的引用材料不能被视为已检查，skill中待建设或待验证的条目也不能提升为已完成成果。

本项目的通用CLI管理阶段和证据记录；这些领域skills保留科学内容与原有阶段规范，两者尚未自动集成为模型自主调度系统。
