# 企业 AI 应用架构师 · 中文学习与实战手册

以大型企业和国内传统行业的 **AI 应用架构师** 为目标，按六个月、24 周设计。每天 2 小时，每周约 14 小时，全期约 336 小时。每周前六天安排 12 小时主线学习与实作，第七天用 2 小时回归、复盘或补漏。主线资料优先用中文，第三方译文和英文参考已标明。模型实验可以用已有模型接口或本地模型，固定响应适合验证应用流程和故障处理。

各月资料表已加入对应的 **B 站视频**，标有建议周次、选看分集和练习。视频计入每周的学习时间，优先按指定分集推进同一项目。统一使用 Python 完成后端、模型接入、工具和工作流练习。遇到旧版 SDK、平台界面或安装命令，按同月官方文档核对。

[视频配套笔记与 Notebook](resources/README.md)按周次列出可读章节、跟练代码和 DeepSeek 版下载入口。当天的资料也放到了对应日计划的学习区。

**已经读完提示词工程或跑过 Notebook？** 走[实战快进路线](weeks/FAST-TRACK.md)。第一次接 DeepSeek，第二次跑评测，第三次看提示词对照和错误输出，通过后进入 RAG。

## 每天 2 小时怎么用

| 时间 | 做什么 | 留下什么 |
| --- | --- | --- |
| 25 分钟 | 看一节视频或一段指定文档，明确当日要解决的问题。 | 一个待验证的判断 |
| 80 分钟 | 动手实现、跑样例、排查失败并记录一次对照或测试。 | 能复跑的代码、配置或结果 |
| 15 分钟 | 写明本次版本、观察到的问题和下一次的起点。 | 学习记录与证据链接 |

每周用前两天理解本周目标并跑一个最小例子，第 3–5 天迁移到工单助手，第 6 天完成对照或故障验证。第 7 天复跑关键用例、整理结果，或补齐尚未通过的验收项。

**六个月的验收**是交付一个可运行、可复测、可评审的企业 AI 应用，能说明业务收益如何衡量、系统如何实现、权限如何约束、改动如何验证、故障如何处理。

| 月份 | 主线 | 月末成果 |
| --- | --- | --- |
| 第 1 个月 | 需求、基线、模型选型和结构化接口 | 可运行的模型服务、15 条起始用例与第一份架构决策 |
| 第 2 个月 | 文档、检索、引用和 RAG 评测 | 可追溯的知识库、对照实验与权限回归 |
| 第 3 个月 | 工具集成、工作流、MCP 与人工确认 | 可查询、可确认提交的流程与工具契约 |
| 第 4 个月 | Agent Harness、状态恢复与幂等 | 检查点、运行轨迹与中断恢复测试 |
| 第 5 个月 | 端到端评测、可观测性与发布 | 质量门槛、成本估算、Compose 启动和回滚记录 |
| 第 6 个月 | 私有化选型、安全治理和架构评审 | 部署方案、权限矩阵、试点验收和评审材料 |

## 24 周目录

每个周目录有 7 份日计划。每天安排 **25 分钟学习、80 分钟实作、15 分钟验收**。第 7 天用于回归、复盘和补漏。

| 阶段 | 周计划 |
| --- | --- |
| 第 1 个月 · 模型基础与最小应用 | [第 1 周](weeks/week-01/README.md) · [第 2 周](weeks/week-02/README.md) · [第 3 周](weeks/week-03/README.md) · [第 4 周](weeks/week-04/README.md) |
| 第 2 个月 · 企业知识架构与 RAG | [第 5 周](weeks/week-05/README.md) · [第 6 周](weeks/week-06/README.md) · [第 7 周](weeks/week-07/README.md) · [第 8 周](weeks/week-08/README.md) |
| 第 3 个月 · 工作流与 MCP | [第 9 周](weeks/week-09/README.md) · [第 10 周](weeks/week-10/README.md) · [第 11 周](weeks/week-11/README.md) · [第 12 周](weeks/week-12/README.md) |
| 第 4 个月 · Agent Harness | [第 13 周](weeks/week-13/README.md) · [第 14 周](weeks/week-14/README.md) · [第 15 周](weeks/week-15/README.md) · [第 16 周](weeks/week-16/README.md) |
| 第 5 个月 · 评测与生产运行 | [第 17 周](weeks/week-17/README.md) · [第 18 周](weeks/week-18/README.md) · [第 19 周](weeks/week-19/README.md) · [第 20 周](weeks/week-20/README.md) |
| 第 6 个月 · 企业部署与架构评审 | [第 21 周](weeks/week-21/README.md) · [第 22 周](weeks/week-22/README.md) · [第 23 周](weeks/week-23/README.md) · [第 24 周](weeks/week-24/README.md) |

## 用一个项目贯穿学习

实战项目是一个**企业 IT 服务助手**，围绕办公设备报修做制度问答、本人进度查询和确认提交。用虚构制度和模拟工单贯穿练习，技术主线采用 Python 3.12、FastAPI 与 Pydantic。先阅读[项目背景、样本与技术平台](project/README.md)，再打开每周的日计划。

| 主线能力 | 项目里要实现什么 | 可用于评审的证据 |
| --- | --- | --- |
| 业务建模与模型选型 | 规定适用范围、人工接管点、准确性和时效要求 | 一页需求、对照基线、选型决策 |
| 企业知识与证据 | 处理制度版本、文档角色、表格和扫描件，返回页码或条款 | 样本集、检索对比、引用与权限测试 |
| 工具和工作流 | 用结构化输入查询系统，控制草稿、确认、提交的顺序 | 对接契约、状态图、正常与异常运行记录 |
| Agent Harness | 管理上下文、工具策略、任务状态、重启恢复和写操作防重 | 检查点和恢复记录、工具轨迹、故障测试 |
| 评测与生产工程 | 管理版本、发布门槛、监控、延迟、成本、回滚和治理 | 评测报告、部署图、发布记录、运营方案 |

在近期岗位样本里，中建七局要求工程条文级溯源和已有系统集成，国家电投数科要求多步骤执行、状态管理和效果评估，海尔明确要求 Harness 选型、任务恢复和工具权限。银行平台岗位进一步要求模型准入、运营治理或算力管理。这里据此安排应用交付主线，平台方向的深度内容放在末尾。岗位样本用于对照能力。[中建七局招聘公告转载](https://www.fenbi.com/page/fenxiaozhaokaodetail/30/1480/471039745751040) · [国家电投数科岗位正文转载](https://agreennest.com/zhaopin/898501d3/) · [海尔招聘官网](https://maker.haier.net/client/job/detail/id/10233567) · [中国银行岗位表第 11 项](https://pic.bankofchina.com/bocappd/appform/202605/P020260511535213767088.pdf#page=2)

## 第 1 个月｜业务建模、模型基础与最小应用

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 先看 Transformer 的总体流程和分词。掌握 Token、上下文窗口和模型输入输出，能解释这些因素如何影响应用。 | [Hugging Face · Transformer](https://huggingface.co/learn/llm-course/zh-CN/chapter1/4) · [分词器](https://huggingface.co/learn/llm-course/zh-CN/chapter2/4) |
| 主读 | 在《面向开发者的 Prompt Engineering》中读提示原则、迭代和推断。选型指南只看质量、成本、延迟和上下文。 | [提示原则](resources/notebooks/02-guidelines-deepseek.ipynb) · [迭代优化](resources/notebooks/03-iterative-deepseek.ipynb) · [推断](resources/notebooks/05-inferring-deepseek.ipynb) · [微软 · AI 模型选型](https://learn.microsoft.com/zh-cn/azure/architecture/ai-ml/guide/choose-ai-model) |
| 实作参考 | 读 JSON Schema 结构化输出示例和接口测试。缺少可用模型接口时，可参照 Qwen 中文文档的本地运行章节挑选本机适用模型。 | [百炼 · 结构化输出](https://help.aliyun.com/zh/model-studio/qwen-structured-output) · [FastAPI · 测试](https://fastapi.tiangolo.com/zh/tutorial/testing/) · [Qwen · Ollama 本地运行](https://qwen.readthedocs.io/zh-cn/stable/run_locally/ollama.html) |
| B 站主看 | **第 1–3 周。** 第 1 周看第 02 集提示原则，第 3 周看第 03 集迭代优化。看完用同一组输入对比两版提示词，记录格式校验结果和失败样例。该系列是 Datawhale 教材推荐的双语字幕版。 | [吴恩达 × OpenAI · 02 提示词构建原则](https://www.bilibili.com/video/BV1ug4y157xA/) · [03 提示词迭代优化](https://www.bilibili.com/video/BV1yh411V7ge/) |
| B 站选看 | **第 1 周。** 了解 Transformer 的整体结构和注意力机制，按需跳看。结合手册的分词器章节解释一个请求如何形成模型输入。 | [跟李沐学 AI · Transformer 论文逐段精读](https://www.bilibili.com/video/BV1pu411o7BE/) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 1 周 | 将案例拆为制度问答、查询本人进度、发起报修。明确业务负责人、人工接管条件和衡量口径。用合成输入建立 15 条样本，标出期望输出或动作，先跑人工或规则基线。 | 一页需求和指标说明、15 条初始用例、第一版基线 |
| 第 2 周 | 用一个模型接口跑通分类和抽取。设计请求、响应及错误契约，校验结构化输出、必填字段和枚举。用固定响应测试缺字段、空响应和服务失败。 | 可独立运行的接口、结构化输出契约和测试 |
| 第 3 周 | 固定样本和输出规范，对比两种提示配置或两个可用模型。分别记录格式通过、任务判断、输入输出用量和响应时延，并按场景整理失败类型。 | 可复算的选型对照表、代表性成功和失败样本 |
| 第 4 周 | 给模型调用设置超时和可控的失败行为，写清什么时候提示重试、什么时候转人工。让新成员按说明运行同一批用例，写出第一份模型选型决策。 | 可复跑原型、第一份架构决策、降级演示 |

**月底验收**

| 验收项 | 完成标准 |
| --- | --- |
| 模型选型 | 在同一批输入上展示两组结果，给出格式通过率、时延与选型依据。 |
| 接口容错 | 演示一次输出无效和一次超时，说明系统如何返回、记录和转人工。 |

## 第 2 个月｜企业知识架构、RAG 与引用

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 第 1–3 章先看 RAG 链路、数据准备、分段和索引。第 4–5 章看关键词和向量检索、混合检索、重排及生成集成。 | [Datawhale · All-in-RAG 正文目录](https://github.com/datawhalechina/all-in-rag/blob/main/docs/README.md) |
| 实作参考 | 看索引方式、Top K 和测试检索。先看返回的原始片段，再检查回答与来源的对应关系。 | [Dify · 设置索引与检索](https://docs.dify.ai/zh/cloud/use-dify/knowledge/create-knowledge/setting-indexing-methods) · [测试检索](https://docs.dify.ai/zh/cloud/use-dify/knowledge/test-retrieval) |
| 主读 | 第 6 章的常用评估工具，先理解检索和回答分别评什么。第一轮用人工标注和可复算的统计。 | [Datawhale · RAG 评估工具](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter6/19_common_tools.md) |
| 进阶参考 | 对照全文、向量、混合检索、元数据过滤与重排的组合方式。用自己选定的后端复现实验。 | [阿里云 · 知识库混合检索与 Rerank](https://help.aliyun.com/zh/tablestore/table-store-service/knowledge-storage-retrieval) |
| B 站主看 | **第 5 周。** 看 Datawhale × 开放原子专题课 4.2，约 16 分钟，先理解检索增强生成的基本链路。看完画出本项目从文档到回答引用的流程。 | [Datawhale · 检索增强生成：原理、实践和应用场景](https://www.bilibili.com/video/BV1Sb421E74u/) |
| B 站跟练 | **第 6 周。** 黑马程序员系列选看 **P46、P49–52**，约 64 分钟。跟做案例拆解、知识库更新、离线入库和在线问答，用自己的制度文档跑通一条带出处的最小链路。 | [黑马程序员 · 大模型 RAG 与 Agent 智能体项目实战，从 P46 开始](https://www.bilibili.com/video/BV1yjz5BLEoY?p=46) |
| B 站专题 | **第 7–8 周。** AI_Julie《AI 工程师-RAG》选看 **02.3、02.8、02.9、05.2**，约 50 分钟，依次看父子分块、RRF 检索融合、重排与 RAGAS。根据失败样例挑一个优化点，在同一题集上比较。 | [AI_Julie · AI 工程师-RAG 合集，从 05.2 进入](https://www.bilibili.com/video/BV1dfTu6uE4L/) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 5 周 | 自编 8–12 份短制度，覆盖 PDF、表格和扫描件，也包括新旧版本及两类角色可见的内容。核查解析后表格与条款是否完整，约定文档版本、生效日、访问范围和来源字段。 | 样本文档、文档与片段元数据、三条解析问题记录 |
| 第 6 周 | 实现文档导入、切分、索引、检索和回答。检索时按访问范围和生效版本过滤，让回答定位到原文件和页码或条款。用同一文档的更新与撤回测试索引同步。 | 可引用的 RAG 原型、知识更新与撤回测试 |
| 第 7 周 | 扩充到约 40–60 条题并标出参考片段，留出约四分之一作最终评估。在其余题上固定文档、分段和 Top K，对比关键词、向量和混合检索。做重排对照时固定候选集合。 | 冻结的题集、Hit@K 与耗时对照、失败归因 |
| 第 8 周 | 抽查回答中的结论能否由引用支持，区分数据、检索与生成问题。复测过期制度、同义问法、无答案及不同角色。挑一个改动，记录改善和退化的用例。 | 引用支持率基线、权限回归和前后对照报告 |

**月底验收**

| 验收项 | 完成标准 |
| --- | --- |
| 质量对照 | 可复算关键词、向量和混合检索的实验。报告 Hit@K、引用支持率及代表性失败。 |
| 访问与版本 | 能指出回答来自哪份有效制度，并演示旧版及无权文档如何被过滤。 |

## 第 3 个月｜业务系统集成、工作流与 MCP

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 先理解顺序编排与移交模式，再看 Hello-Agents 第 4 章的 ReAct。根据业务约束划分固定步骤和模型可以决策的步骤。 | [微软 · AI 代理编排模式](https://learn.microsoft.com/zh-cn/azure/architecture/ai-ml/guide/ai-agent-design-patterns) · [Datawhale · Hello-Agents](https://github.com/datawhalechina/hello-agents) |
| 主读 | 看 Host、Client、Server 和 Tools。分清工具描述、输入约定及调用结果。 | [MCP · 架构概览，社区中文译文](https://mcpcn.com/docs/2026-07-28/learn/architecture/) |
| 实作参考 | 看人工介入节点的表单、暂停和恢复流程，参考其交互方式实现确认环节。 | [Dify · 人工介入](https://docs.dify.ai/zh/cloud/use-dify/nodes/human-input) |
| B 站主看 | **第 9 周。** 看 Hello-Agents 第 4 章上集的 ReAct 演示，关注模型如何选择工具并使用工具返回值。看完画出固定流程和模型可决策步骤的边界。 | [Datawhale · Hello-Agents 第四章：智能体范式构建（上）](https://www.bilibili.com/video/BV12Z63BCEn6/) |
| B 站主看 | **第 10 周。** 看《从零开始写一个 MCP》第 1 集，约 10 分钟，理解 Host、Client 和 Server。再按当前文档用 SDK 接入自己的只读工单查询。 | [从零开始写一个 MCP（1）· 基本概念](https://www.bilibili.com/video/BV1zpdNYZErC/) |
| 实作参考 | **第 10–11 周。** 用 Pydantic 定义输入与输出，用 MCP Python SDK 封装只读查询。提交操作由应用工作流在检查身份、草稿版本和确认状态后调用。 | [MCP · 构建服务端，选 Python](https://modelcontextprotocol.io/docs/develop/build-server) · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 9 周 | 画出问答、查单、草稿、确认、提交和取消的业务状态。定义工具的输入、输出、错误类型、可见角色及调用时限。对只读和写入工具分别确定允许的状态。 | 状态图、工具契约、查询与提交权限清单 |
| 第 10 周 | 用 FastAPI 实现模拟工单 API，用 MCP Python SDK 将本人进度查询注册为只读工具。服务端从可信会话取身份，测试有权限、无权限、无记录、接口超时。 | 可演示的只读工具及接口测试 |
| 第 11 周 | 在提交前展示确认摘要，绑定身份、草稿版本和实际内容，修改后重新确认。进入提交动作前校验确认和权限。用模拟下游记录成功、取消与拒绝的结果。 | 有确认的提交流程、确认和取消测试 |
| 第 12 周 | 在同一批任务上对比固定工作流和模型选择只读工具的方案。记录任务完成、误调用、耗时和排查步骤，按场景选择编排方式并写出理由。 | 编排选型记录、业务流程回归结果 |

**月底验收**

| 验收项 | 完成标准 |
| --- | --- |
| 任务路径 | 连续演示制度问答、本人查询、确认提交和取消。 |
| 授权与确认 | 演示角色不符以及确认后草稿发生变化时的处理，保留接口测试和工具轨迹。 |

## 第 4 个月｜Agent Harness、上下文与可靠执行

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 读上下文与系统状态、Session 生命周期与恢复。可以把对话历史、当前模型输入和业务状态分别画出来。 | [Datawhale《How Agentic》第 3 章 · 理解上下文](https://github.com/datawhalechina/how-agentic/blob/main/docs/zh/part01/chapter03.md) · [阿里云 AgentCore · 托管 Harness 运行机制](https://help.aliyun.com/zh/agentcore/managed-harness-capability-and-runtime) |
| 主读 | 读检查点、暂停恢复、确定性和幂等。区分恢复一次执行和重新发起一个业务动作。 | [LangGraph · 持久化执行，社区中文译文](https://docs.langchain.org.cn/oss/python/langgraph/durable-execution) |
| 进阶参考 | 用会话隔离、暂时性失败和幂等处理设计恢复测试。逐项区分可以重放、需要查询结果、需要人工接管的动作。 | [阿里云 AgentCore · 会话机制与隔离](https://help.aliyun.com/zh/agentcore/session-mechanism-and-session-isolation) · [微软 · 重试模式](https://learn.microsoft.com/zh-cn/azure/architecture/patterns/retry) · [微软 · 幂等使用者模式](https://learn.microsoft.com/zh-cn/azure/architecture/patterns/idempotent-consumer) |
| 案例参考 | 看规则与工具如何提供给 Agent，如何用持续反馈校验执行结果。将研发案例中的约束和反馈方法用在工单流程。 | [OpenAI · Harness Engineering 简体中文版](https://openai.com/zh-Hans-CN/index/harness-engineering/) |
| B 站导读 | **第 13 周。** 在尚硅谷 LangGraph 系列先选看 **P08、P09** 的框架定位、状态、节点和边，约 14 分钟。用项目中的查单、等待确认和提交画一张状态图。 | [尚硅谷 · LangGraph 入门，从 P09 进入](https://www.bilibili.com/video/BV1z3NY66EY1?p=9) |
| B 站跟练 | **第 14–15 周。** 选看分集标题以 **65、71、73、86** 开头的四节，分别对应数据库检查点、失败恢复、错误恢复和人工介入演示，合计约 34 分钟。照着做暂停、重启与恢复，再用本项目的下游模拟验证写操作防重。 | [尚硅谷 · LangGraph 智能体项目实战](https://www.bilibili.com/video/BV1z3NY66EY1/) |

Harness 是围绕模型的运行层。在这个练习里，它承担上下文组装、工具调用策略、任务持久化、暂停和恢复、执行预算及事件记录。先用一个框架或一个可测试的后端实现运行机制。对比选型时再看现成 Harness 能否满足状态、扩展接口和运营要求。

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 13 周 | 分开存储对话、任务和工具结果。约定会话 ID、任务 ID、调用 ID、上下文预算和事件顺序。用相同任务对比完整历史与筛选上下文，记录质量和用量变化。 | 状态结构、上下文组装规则与对照表 |
| 第 14 周 | 给等待确认与工具完成点写检查点。模拟服务重启并恢复任务，重新校验身份和草稿版本，同时验证任务取消和执行时间上限。 | 暂停与恢复轨迹、状态迁移测试、运行预算说明 |
| 第 15 周 | 按同一申请使用稳定的业务幂等键并让模拟下游去重。分别演练重复确认、并发提交和下游成功后响应丢失，查明下游状态后再决定是否重试。 | 幂等契约、未知结果处理方案、恢复测试 |
| 第 16 周 | 验证长上下文、权限变化、工具超时、用户取消和达到预算上限时的处理。对比一次正常与异常轨迹，解释哪些信息保存在运行层以及如何接手排障。 | Harness 设计与取舍、故障用例、异常轨迹 |

**月底验收**

| 验收项 | 完成标准 |
| --- | --- |
| 检查点恢复 | 服务重启后恢复到预期业务状态，沿轨迹能定位恢复点和执行结果。 |
| 写入防重 | 下游结果未知时先查询真实状态。在重复确认和并发请求下核对只产生一条模拟工单。 |

## 第 5 个月｜评测体系、生产运行与发布

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 区分组件测试、系统测试和模型评估。读轨迹评估器的输入与预期，学习怎样从过程定位失误。 | [微软 · 测试和评估 AI 工作负载](https://learn.microsoft.com/zh-cn/azure/well-architected/ai/test) · [百炼 · Evolution 评估器](https://help.aliyun.com/zh/model-studio/agenteval-grader) |
| 主读 | 看 Trace、Span、指标和日志，再看 SLI 与 SLO。定义任务成功、响应时延、工具故障和人工接管的可观察口径。 | [OpenTelemetry · 可观测性入门](https://opentelemetry.io/zh/docs/concepts/observability-primer/) · [Google Cloud · SLO 监控](https://docs.cloud.google.com/stackdriver/docs/solutions/slo-monitoring?hl=zh-cn) |
| 实作参考 | 看模型用量、缓存和成本，理解网关令牌限流与滚动发布的职责。按所选部署方式实现对应练习。 | [微软 · AI 工作负载成本优化](https://learn.microsoft.com/zh-cn/startups/build/ai/ai-cost-optimization) · [Higress · 令牌限流](https://higress.ai/docs/ai/scene-guide/token-management) · [Kubernetes · 滚动更新](https://kubernetes.io/zh-cn/docs/tutorials/kubernetes-basics/update/update-intro/) |
| B 站主看 | **第 17–18 周。** 从 **11:17** 看调用时间线，**14:02** 看评测，**16:01** 看一次工具失败。用同样的思路为工单助手标注一次正常轨迹和一次失败轨迹。 | [肖恩君 Sean · AI Agent 可观测性与 Evals 实测](https://www.bilibili.com/video/BV1k4HZ6xEHR/) |
| B 站跟练 | **第 18 周。** 选看 OpenTelemetry 课程的 **21:43** 追踪、**25:33** 上下文传播和 **45:29** 分布式追踪。让应用与模拟工单服务出现在同一条轨迹上，核对父子 Span。 | [OpenTelemetry 课程 · 深入理解软件性能](https://www.bilibili.com/video/BV18urMBCEqD/) |
| B 站跟练 | **第 20 周。** 尚硅谷 Docker 速通选看 **P18–20** 的 Compose 定义和 Dockerfile，约 26 分钟。用 Compose 启动应用和模拟下游，保存启动步骤、健康检查和镜像版本。 | [尚硅谷 · Docker 部署到实战，从 P18 开始](https://www.bilibili.com/video/BV1Zn4y1X7AZ/?p=18) · [Docker Compose 快速开始，英文参考](https://docs.docker.com/compose/gettingstarted/) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 17 周 | 复用第 8 周基线并加入工具参数、权限、提交与恢复等端到端用例。分别记录确定性规则、人工标注和模型评分口径，复核裁判模型与人工意见有分歧的样本。 | 评分标准、可重复运行的回归集和失败分布 |
| 第 18 周 | 让应用和模拟工单服务传递 Trace 上下文，将模型、检索、工具与状态变化串起来。按任务类型记录成功率、延迟、接管率和成本，并用两条轨迹定位差别。 | 一条成功和一条失败的跨服务轨迹、指标摘要 |
| 第 19 周 | 在自己的模拟环境用两档负载跑同一批任务，记录请求量、样本数、P95 和用量。估算日常和峰值两种成本，模拟模型或下游不可用，验证限时与降级。 | 容量成本表、性能结果、超时和降级演练记录 |
| 第 20 周 | 用 Docker Compose 搭试运行环境，记录应用镜像、模型、提示、索引和工作流版本。演练旧版到新版并回滚，复跑关键路径，确认正在处理的任务与新请求的结果。 | 一键启动配置、版本清单、发布和回滚记录 |

**月底验收**

| 验收项 | 完成标准 |
| --- | --- |
| 发布门槛 | 用同一批样本展示新版的收益、退化和人工复核结果，按用例确认是否达到上线门槛。 |
| 生产运行 | 从空环境启动应用，用轨迹定位一次失败，给出容量假设、成本和回滚结果。 |

## 第 6 个月｜企业部署、安全治理与架构评审

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 读 AI 工作负载的设计原则。重点看可靠性、安全、性能、成本与运营，画清应用组件及模型服务的部署边界。 | [微软 · AI 工作负载设计原则](https://learn.microsoft.com/zh-cn/azure/well-architected/ai/design-principles) · [应用程序设计](https://learn.microsoft.com/zh-cn/azure/well-architected/ai/application-design) |
| 主读 | 阅读提示注入、信息泄露、过度代理及向量数据风险的防护原则。用数据流向、工具授权和人工审批做架构检查。 | [OWASP 中国 · 大语言模型应用十大风险](https://www.owasp.org.cn/sys-nd/26.html) · [智能体应用安全指南](https://www.owasp.org.cn/sys-nd/21.html) |
| 进阶参考 | 设计上线前的风险登记、人工审查和运维分工，并在评审中说明验证证据。 | [微软 · AI 工作负荷中的负责任 AI](https://learn.microsoft.com/zh-cn/azure/well-architected/ai/responsible-ai) |
| 实作参考 | 写两份架构决策记录，并用真实项目的验收要求检查评审材料。 | [微软 · 维护架构决策记录](https://learn.microsoft.com/zh-cn/azure/well-architected/architect-role/architecture-decision-record) · [南方电网 · 调度智能体平台招标](https://cxwt.sc.csg.cn/zbgg/1200450491.jhtml) |
| B 站进阶选看 | **第 21 周。** 采用 Kubernetes 路线时看 **3.3.3 Deployment 滚动更新**与 **3.3.4 回滚版本**，约 28 分钟。结合第 20 周的版本验证，加做一次滚动发布和回滚。 | [Kubernetes 入门与微服务实战 · 滚动更新与回滚](https://www.bilibili.com/video/BV1MT411x7GH/) |
| B 站选看 | **第 22 周。** 看企业 AI 资产盘点、风险分级和审计证据。结合 OWASP 文档把治理要求变成项目评审里的权限矩阵和验收证据。 | [艾威培训 · 从 AI 狂热到 AI 可信治理的企业实践](https://www.bilibili.com/video/BV1W78E6BE15/) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 21 周 | 比较托管模型与私有化部署，画出身份、应用、模型、数据库、日志的网络边界和数据流。记录容量、升级与运维分工，按目标岗位选做 Kubernetes 或信创兼容性验证。 | 部署架构图、两种部署方案对照、关键取舍 |
| 第 22 周 | 整理角色与权限矩阵、审计字段和数据保留规则。用合成用例核对隔离、资料引用范围、外部内容与人工确认的边界。检查日志中的敏感字段遮蔽。 | 权限矩阵、审计样例、上线前防护验收清单 |
| 第 23 周 | 写试点方案，明确业务责任方、覆盖范围、退出条件和指标。用预留数据跑最终评估，将试点预估与模拟实测分栏，整理能交给运维的故障处理流程。 | 最后一轮评测报告、试点方案与运行手册 |
| 第 24 周 | 做一次 15 分钟架构评审，按业务价值、选型、端到端流程、风险与验收组织说明。展示引用、确认提交和一次失败恢复。让他人按说明启动并复测一个案例。 | 完整评审包、讲解提纲与独立复跑记录 |

**月底验收**

| 验收项 | 完成标准 |
| --- | --- |
| 架构评审 | 15 分钟内说明业务范围、备选方案、关键取舍、风险和收益如何衡量，并演示故障恢复。 |
| 交接与复跑 | 他人能按项目说明启动系统、复跑一条用例并找到相应证据。使用模拟数据时写明测试条件。 |

## 直接可用的评测与评审清单

评测表建议用 `用例 ID｜角色｜输入｜参考出处｜预期动作｜实际结果｜轨迹 ID｜评判｜失败环节`。每轮记录模型、提示、检索配置和应用版本，保留参与分子、分母统计的样本范围。

| 指标或门槛 | 怎样核对 |
| --- | --- |
| 检索 Hit@K | 有参考片段的样本中，前 K 条至少命中一个参考片段的比例。 |
| 引用支持率 | 抽查回答中的可验证结论，记录引用片段能够支持该结论的比例。出处、版本和适用范围一并核对。 |
| 任务成功率 | 从业务结果判定成功。查询需核对状态，提交需核对下游记录。同一批样本统计各任务类型。 |
| 高影响用例 | 角色授权、用户确认、重复提交和恢复结果作为发布门槛。用独立用例逐项验证。 |
| 延迟与成本 | 用同一流量和测试条件比较 P95。按请求数、实际用量和单位价格估算，分别记录模型、检索和平台成本。 |

最终评审包包含五件东西：**一页业务与验收说明、两张架构图和关键决策记录、一个可运行原型、可复测的评测与故障演练报告、一份成本与上线方案**。

## 按岗位加深的边界

| 目标方向 | 主线完成后再加练 |
| --- | --- |
| 企业内部 AI 应用架构 | 做角色权限、业务连接器和统一评测模板，验证迁移到第二条流程时能复用什么。 |
| Agent 平台或 Harness 架构 | 加模型网关、工具注册与版本、长任务调度和租户额度。平台岗位涉及自有模型时，再学习推理服务化、微调和算力管理。 |
| 解决方案架构或 FDE | 加需求工作坊、试点价值证明、客户验收和推广计划，明确交付及后续运营的职责。 |

## 开始学习

先看[实战项目说明](project/README.md)，了解公司现有流程、技术平台和虚构数据。接着打开[第 1 周第 1 天](weeks/week-01/day-01.md)，用完整样例写出一页业务流程定义。
