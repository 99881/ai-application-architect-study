# 企业 AI 应用架构师 · 中文学习与实战手册

以大型企业和国内传统行业的 **AI 应用架构师** 为目标，按六个月、24 周设计，每周 4–6 小时。每周用约 1–2 小时读指定章节，余下时间做练习、运行测试和记录结果。主线资料优先用中文，第三方译文已标明。模型实验可以用已有模型接口或本地模型，固定响应可用于验证应用流程和故障处理。

各月资料表已加入对应的 **B 站视频**，标有建议周次、选看分集和练习。视频计入每周的学习时间，优先按指定分集推进同一项目。用一套后端实现完成每周作业，Java 与 Python 可以选其中一条。遇到旧版 SDK、平台界面或安装命令，按同月官方文档核对。

**六个月的验收**是交付一个可运行、可复测、可评审的企业 AI 应用，能说明业务收益如何衡量、系统如何实现、权限如何约束、改动如何验证、故障如何处理。

## 用一个项目贯穿学习

独立设计一个**企业制度问答与服务工单助手**，用自编制度、合成工单和模拟接口。选一条单纯的服务流程，例如办公设备报修。项目先从回答报修规则起步，逐步支持查询本人报修工单、生成申请草稿和经确认后提交。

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
| 主读 | 在《面向开发者的 Prompt Engineering》中读提示原则、迭代和推断。选型指南只看质量、成本、延迟和上下文。 | [Datawhale · LLM Cookbook](https://github.com/datawhalechina/llm-cookbook) · [微软 · AI 模型选型](https://learn.microsoft.com/zh-cn/azure/architecture/ai-ml/guide/choose-ai-model) |
| 实作参考 | 读 JSON Schema 结构化输出示例和接口测试。缺少可用模型接口时，可参照 Qwen 中文文档的本地运行章节挑选本机适用模型。 | [百炼 · 结构化输出](https://help.aliyun.com/zh/model-studio/qwen-structured-output) · [FastAPI · 测试](https://fastapi.tiangolo.com/zh/tutorial/testing/) · [Qwen · Ollama 本地运行](https://qwen.readthedocs.io/zh-cn/stable/run_locally/ollama.html) |
| B 站主看 | **第 1–2 周。** 看第 02 集提示原则、第 03 集迭代优化。看完用同一组输入对比两版提示词，记录格式校验结果和失败样例。该系列是 Datawhale 教材推荐的双语字幕版。 | [吴恩达 × OpenAI · 02 提示词构建原则](https://www.bilibili.com/video/BV1ug4y157xA/) · [03 提示词迭代优化](https://www.bilibili.com/video/BV1yh411V7ge/) |
| B 站选看 | **第 1 周。** 了解 Transformer 的整体结构和注意力机制，按需跳看。结合手册的分词器章节解释一个请求如何形成模型输入。 | [跟李沐学 AI · Transformer 论文逐段精读](https://www.bilibili.com/video/BV1pu411o7BE/) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 1 周 | 将案例拆成制度问答、查询本人进度、发起报修三类任务。定义验收人、业务风险、数据来源和人工接管条件。用十几条带期望行为的输入建立规则或人工基线。 | 一页需求与验收说明、15 条起始样本 |
| 第 2 周 | 用一个模型接口跑通分类和信息提取。约定必要字段、缺字段与无答案的行为，服务端验证结构化响应。 | 可运行的最小接口、输入输出示例 |
| 第 3 周 | 在同一批输入上比较两个可用模型或两套提示配置，固定其他条件，记录分类、格式、延迟和用量。 | 模型或提示对比表、失败样例 |
| 第 4 周 | 补齐格式错误、超时、空响应等测试，并写明新成员如何启动和复现。记录模型选型和触发回退的依据。 | 最小原型、测试记录、第一份架构决策 |

**月底验收** — 能复跑接口，解释何时用规则、何时调用模型，并展示模型失败时应用如何处理。预算时间有限时先用同一模型做两套配置的对比。

## 第 2 个月｜企业知识架构、RAG 与引用

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 第 1–3 章先看 RAG 链路、数据准备、分段和索引。第 4–5 章看关键词和向量检索、混合检索、重排及生成集成。 | [Datawhale · All-in-RAG 正文目录](https://github.com/datawhalechina/all-in-rag/blob/main/docs/README.md) |
| 实作参考 | 看索引方式、Top K 和测试检索。先看返回的原始片段，再检查回答与来源的对应关系。 | [Dify · 设置索引与检索](https://docs.dify.ai/zh/cloud/use-dify/knowledge/create-knowledge/setting-indexing-methods) · [测试检索](https://docs.dify.ai/zh/cloud/use-dify/knowledge/test-retrieval) |
| 主读 | 第 6 章的常用评估工具，先理解检索和回答分别评什么。第一轮用人工标注和可复算的统计。 | [Datawhale · RAG 评估工具](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter6/19_common_tools.md) |
| B 站主看 | **第 5 周。** 看 Datawhale × 开放原子专题课 4.2，约 16 分钟，先理解检索增强生成的基本链路。看完画出本项目从文档到回答引用的流程。 | [Datawhale · 检索增强生成：原理、实践和应用场景](https://www.bilibili.com/video/BV1Sb421E74u/) |
| B 站跟练 | **第 6 周。** 黑马程序员系列选看 **P46、P49–52**，约 64 分钟。跟做案例拆解、知识库更新、离线入库和在线问答，用自己的制度文档跑通一条带出处的最小链路。 | [黑马程序员 · 大模型 RAG 与 Agent 智能体项目实战，从 P46 开始](https://www.bilibili.com/video/BV1yjz5BLEoY?p=46) |
| B 站专题 | **第 7–8 周。** AI_Julie《AI 工程师-RAG》选看 **02.3、02.8、02.9、05.2**，约 50 分钟，依次看父子分块、RRF 检索融合、重排与 RAGAS。根据失败样例挑一个优化点，在同一题集上比较。 | [AI_Julie · AI 工程师-RAG 合集，从 05.2 进入](https://www.bilibili.com/video/BV1dfTu6uE4L/) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 5 周 | 自编 8–12 份短文档，包含版本变更、表格、扫描件和仅服务人员可见的规则。给每个片段保存来源、版本、生效日及访问范围。 | 文档目录、分段和元数据约定 |
| 第 6 周 | 跑通入库、索引、检索、生成与引用。查询先按角色和生效范围过滤，回答链接到制度文件及页码或条款。证据不足时转人工。 | 可追溯的 RAG 原型 |
| 第 7 周 | 将题集扩至 30–40 条，标出参考片段。固定语料、分段、Top K 和生成设置，在同一批题上对比关键词与混合检索。选做重排实验时固定召回候选，只改重排。记录 Hit@K，并按数据、检索和生成归类失败。 | 固定题集、检索对照与失败分类 |
| 第 8 周 | 用第 7 周的题集抽样检查引用是否支持结论，记录无答案时是否转人工。发布一版新制度，复测旧版、无权访问和证据不足的处理。预留一批题到后期验收。 | 引用评测基线、知识版本与权限回归 |

**月底验收** — 回答能定位到具体来源和适用版本，每条测试能解释是否通过。错误率按样本类型分别记录，保留可复查的失败实例。

## 第 3 个月｜业务系统集成、工作流与 MCP

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 先理解顺序编排与移交模式，再看 Hello-Agents 第 4 章的 ReAct。根据业务约束划分固定步骤和模型可以决策的步骤。 | [微软 · AI 代理编排模式](https://learn.microsoft.com/zh-cn/azure/architecture/ai-ml/guide/ai-agent-design-patterns) · [Datawhale · Hello-Agents](https://github.com/datawhalechina/hello-agents) |
| 主读 | 看 Host、Client、Server 和 Tools。分清工具描述、输入约定及调用结果。 | [MCP · 架构概览，社区中文译文](https://mcpcn.com/docs/2026-07-28/learn/architecture/) |
| 实作参考 | 看人工介入节点的表单、暂停和恢复流程，参考其交互方式实现确认环节。 | [Dify · 人工介入](https://docs.dify.ai/zh/cloud/use-dify/nodes/human-input) |
| B 站主看 | **第 9 周。** 看 Hello-Agents 第 4 章上集的 ReAct 演示，关注模型如何选择工具并使用工具返回值。看完画出固定流程和模型可决策步骤的边界。 | [Datawhale · Hello-Agents 第四章：智能体范式构建（上）](https://www.bilibili.com/video/BV12Z63BCEn6/) |
| B 站主看 | **第 10 周。** 看《从零开始写一个 MCP》第 1 集，约 10 分钟，理解 Host、Client 和 Server。再按当前文档用 SDK 接入自己的只读工单查询。 | [从零开始写一个 MCP（1）· 基本概念](https://www.bilibili.com/video/BV1zpdNYZErC/) |
| B 站 Java 选看 | **第 10–11 周。** 用 Java 实现工单助手时，选看 **P18 编写 Tools、P19 Function Calling**，用 Spring AI 实现工具契约与调用。MCP 的 Host、Client 和 Server 仍按上面的协议章节学习。 | [黑马程序员 · Spring AI 大模型应用实战](https://www.bilibili.com/video/BV1MtZnYtEB3/) · [Spring AI · 工具调用，英文参考](https://docs.spring.io/spring-ai/reference/api/tools.html) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 9 周 | 画清问答、查单、生成草稿、确认提交和取消的业务状态。选择查询本人进度作为第一个只读工具。 | 流程图、工具输入与错误契约 |
| 第 10 周 | 接模拟工单 API，将查询注册为 MCP Tool。服务端从可信会话取身份，测试有权限、无权限、无记录、接口超时。 | 可演示的只读工具及接口测试 |
| 第 11 周 | 接入提交工具，将确认绑定到用户身份、草稿版本和提交内容，修改草稿后重新确认。应用在实际调用前执行授权和参数校验。 | 有人工确认的提交流程 |
| 第 12 周 | 对比固定工作流和由模型选择只读工具的方案，比较完成率、误调用和解释成本，为案例选一种。 | 方案对比、业务流程回归记录 |

**月底验收** — 能演示一次规则问答、一次只读查询和一次经确认的提交。把业务工作流、模型决策、MCP 工具协议和应用授权的职责讲清楚。

## 第 4 个月｜Agent Harness、上下文与可靠执行

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 读上下文与系统状态、Session 生命周期与恢复。可以把对话历史、当前模型输入和业务状态分别画出来。 | [Datawhale《How Agentic》第 3 章 · 理解上下文](https://github.com/datawhalechina/how-agentic/blob/main/docs/zh/part01/chapter03.md) · [阿里云 AgentCore · 托管 Harness 运行机制](https://help.aliyun.com/zh/agentcore/managed-harness-capability-and-runtime) |
| 主读 | 读检查点、暂停恢复、确定性和幂等。区分恢复一次执行和重新发起一个业务动作。 | [LangGraph · 持久化执行，社区中文译文](https://docs.langchain.org.cn/oss/python/langgraph/durable-execution) |
| 案例参考 | 看规则与工具如何提供给 Agent，如何用持续反馈校验执行结果。将研发案例中的约束和反馈方法用在工单流程。 | [OpenAI · Harness Engineering 简体中文版](https://openai.com/zh-Hans-CN/index/harness-engineering/) |
| B 站导读 | **第 13 周。** 在尚硅谷 LangGraph 系列先选看 **P08、P09** 的框架定位、状态、节点和边，约 14 分钟。用项目中的查单、等待确认和提交画一张状态图。 | [尚硅谷 · LangGraph 入门，从 P09 进入](https://www.bilibili.com/video/BV1z3NY66EY1?p=9) |
| B 站跟练 | **第 14–15 周。** 选看分集标题以 **65、71、73、86** 开头的四节，分别对应数据库检查点、失败恢复、错误恢复和人工介入演示，合计约 34 分钟。照着做暂停、重启与恢复，再用本项目的下游模拟验证写操作防重。 | [尚硅谷 · LangGraph 智能体项目实战](https://www.bilibili.com/video/BV1z3NY66EY1/) |

Harness 是围绕模型的运行层。在这个练习里，它承担上下文组装、工具调用策略、任务持久化、暂停和恢复、执行预算及事件记录。先用一个框架或一个可测试的后端实现运行机制。对比选型时再看现成 Harness 能否满足状态、扩展接口和运营要求。

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 13 周 | 设计运行记录，区分会话 ID、业务任务 ID 和调用 ID。按需组装模型输入，保留必需的用户意图、权限范围和未完成步骤，并设置调用次数及时间预算。 | 上下文规则、状态持久化结构 |
| 第 14 周 | 在等待确认处写检查点。重启服务后从已保存任务继续，同时重新验证用户身份及草稿版本。 | 暂停和重启恢复录屏或轨迹 |
| 第 15 周 | 为提交约定稳定的业务幂等键，并在模拟下游按该键去重。模拟下游已成功但响应丢失，通过查询真实状态决定是否继续。 | 超时处理、重复提交与未知结果测试 |
| 第 16 周 | 验证长上下文、工具失败、用户取消、权限变化和达到预算上限的处理。用运行轨迹对比两种实现或配置并说明取舍。 | Harness 选型记录、故障用例和轨迹 |

**月底验收** — 运行轨迹可追溯。服务重启能恢复到合适的状态，下游结果未知时先辨明业务结果，重试和重复确认只产生一条模拟工单记录。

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
| 第 17 周 | 复用第 8 周的检索与引用基线，加入工具参数、权限、提交和恢复用例，建立端到端回归集。另留一批到最终验收。先规则评分，再抽样人工复核。 | 端到端用例、评分规则和版本对比 |
| 第 18 周 | 为模型、检索和工具调用记录追踪信息，跨应用与模拟工单服务传递 Trace 上下文。定义任务成功率、P95 延迟、平均任务成本和接管率。 | 一条成功和一条失败请求的跨服务轨迹 |
| 第 19 周 | 做两种流量假设的成本估算，按输入输出 Token 与其他运行成本拆分。测试模型超时和上游不可用时的限时、降级与恢复。 | 容量与成本表、故障演练记录 |
| 第 20 周 | 用 Compose 搭可复现的试运行环境，记录应用镜像、模型、提示、语料索引和工作流版本。执行一次升级和回滚，跑最小回归集，复查进行中的任务。 | 启动配置、发布回滚记录与上线检查表 |

**月底验收** — 能用同一批用例说明版本改动的收益和退化。能沿一次失败轨迹定位问题，给出估算口径，并展示回滚后对新请求和既有任务的验证结果。

## 第 6 个月｜企业部署、安全治理与架构评审

| 优先级 | 读到哪里 | 中文资料 |
| --- | --- | --- |
| 主读 | 读 AI 工作负载的设计原则。重点看可靠性、安全、性能、成本与运营，画清应用组件及模型服务的部署边界。 | [微软 · AI 工作负载设计原则](https://learn.microsoft.com/zh-cn/azure/well-architected/ai/design-principles) · [应用程序设计](https://learn.microsoft.com/zh-cn/azure/well-architected/ai/application-design) |
| 主读 | 阅读提示注入、信息泄露、过度代理及向量数据风险的防护原则。用数据流向、工具授权和人工审批做架构检查。 | [OWASP 中国 · 大语言模型应用十大风险](https://www.owasp.org.cn/sys-nd/26.html) · [智能体应用安全指南](https://www.owasp.org.cn/sys-nd/21.html) |
| 实作参考 | 写两份架构决策记录，并用真实项目的验收要求检查评审材料。 | [微软 · 维护架构决策记录](https://learn.microsoft.com/zh-cn/azure/well-architected/architect-role/architecture-decision-record) · [南方电网 · 调度智能体平台招标](https://cxwt.sc.csg.cn/zbgg/1200450491.jhtml) |
| B 站进阶选看 | **第 21 周。** 采用 Kubernetes 路线时看 **3.3.3 Deployment 滚动更新**与 **3.3.4 回滚版本**，约 28 分钟。结合第 20 周的版本验证，加做一次滚动发布和回滚。 | [Kubernetes 入门与微服务实战 · 滚动更新与回滚](https://www.bilibili.com/video/BV1MT411x7GH/) |
| B 站选看 | **第 22 周。** 看企业 AI 资产盘点、风险分级和审计证据。结合 OWASP 文档把治理要求变成项目评审里的权限矩阵和验收证据。 | [艾威培训 · 从 AI 狂热到 AI 可信治理的企业实践](https://www.bilibili.com/video/BV1W78E6BE15/) |

| 周次 | 学完就做 | 本周交付 |
| --- | --- | --- |
| 第 21 周 | 比较专有网络或私有部署与托管模型的方案，标出身份、数据流向、模型连通性、运维职责和成本。需要 Kubernetes 时，加做滚动发布和回滚。目标岗位涉及信创时，加一页兼容性验证计划。 | 部署架构图、部署选型记录 |
| 第 22 周 | 联合验证知识权限、工具权限、确认边界、日志记录及数据脱敏。以合成样本检查旧制度、跨角色查询和外部文档的非业务指令不会改变授权。 | 权限矩阵、审计样例和回归结果 |
| 第 23 周 | 按场景画出业务链路、AI 组件、系统接口和上线步骤，完成试点方案。定义采用率、任务成功率、人工处理耗时和扩围条件。 | 试点与运营方案、上线标准 |
| 第 24 周 | 做一次 15 分钟架构评审。展示问答引用、申请提交、一次失败恢复和两版评测。将资料整理成可被他人复跑与核验的项目包。 | 五项成果齐备的评审材料 |

**月底验收** — 能把一条业务伴随需求、架构决策、系统实现、评测和发布方案从头讲清，并拿出对应运行证据。作品中标明合成数据、测试条件与模拟接口，真实业务收益按上线观测填写。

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

**第一周启动** — 先用 1 小时读 Transformer、分词和提示原则，接着写一页服务场景和验收规则，再准备 15 条带期望行为的请求。用规则或人工执行一遍保存基线，下周接入模型后复跑同一批输入。
