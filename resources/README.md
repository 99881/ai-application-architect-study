# 视频配套笔记与 Notebook

[学习路线](../README.md#24-周目录) · [从第 1 周第 1 天开始](../weeks/week-01/day-01.md)

下表的日计划链接采用「周/日」，例如 1/3 是第 1 周第 3 天。在日计划的学习区也可以打开对应资料。视频、笔记和跟练共用每天原有的学习时间。

## 提示词工程 Notebook

GitHub 上可以打开阅读。要运行代码，下载 `.ipynb` 后用 Jupyter 打开，依次运行安装与初始化单元格，再选中文例子跟练。初始化会读取 `DEEPSEEK_API_KEY` 环境变量，或在当前会话提示隐藏输入。模型使用 `deepseek-flash`，生成文字可能与原课示例有差别。[DeepSeek 中文接入文档](https://api-docs.deepseek.com/zh-cn/)

| 日计划 | 课程章节 | 本仓库 DeepSeek 版 | Datawhale 源文件 |
| --- | --- | --- | --- |
| [1/1](../weeks/week-01/day-01.md)、[1/3](../weeks/week-01/day-03.md) | 第 02 讲 · 提示原则 | [DeepSeek Notebook · 提示原则](notebooks/02-guidelines-deepseek.ipynb) · [下载 .ipynb](https://raw.githubusercontent.com/99881/ai-application-architect-study/main/resources/notebooks/02-guidelines-deepseek.ipynb) | [Datawhale 原版](https://github.com/datawhalechina/llm-cookbook/blob/3c336be6dead390ce6f9472517663875cc4645d0/content/%E5%BF%85%E4%BF%AE%E4%B8%80-Prompt%20Engineering%20For%20Developers/2.%20%E6%8F%90%E7%A4%BA%E5%8E%9F%E5%88%99%20Guidelines.ipynb) |
| [2/3](../weeks/week-02/day-03.md) | 第 05 讲 · 推断与信息提取 | [DeepSeek Notebook · 推断与信息提取](notebooks/05-inferring-deepseek.ipynb) · [下载 .ipynb](https://raw.githubusercontent.com/99881/ai-application-architect-study/main/resources/notebooks/05-inferring-deepseek.ipynb) | [Datawhale 原版](https://github.com/datawhalechina/llm-cookbook/blob/3c336be6dead390ce6f9472517663875cc4645d0/content/%E5%BF%85%E4%BF%AE%E4%B8%80-Prompt%20Engineering%20For%20Developers/5.%20%E6%8E%A8%E6%96%AD%20Inferring.ipynb) |
| [3/1](../weeks/week-03/day-01.md)、[3/4](../weeks/week-03/day-04.md) | 第 03 讲 · 迭代优化 | [DeepSeek Notebook · 迭代优化](notebooks/03-iterative-deepseek.ipynb) · [下载 .ipynb](https://raw.githubusercontent.com/99881/ai-application-architect-study/main/resources/notebooks/03-iterative-deepseek.ipynb) | [Datawhale 原版](https://github.com/datawhalechina/llm-cookbook/blob/3c336be6dead390ce6f9472517663875cc4645d0/content/%E5%BF%85%E4%BF%AE%E4%B8%80-Prompt%20Engineering%20For%20Developers/3.%20%E8%BF%AD%E4%BB%A3%E4%BC%98%E5%8C%96%20Iterative.ipynb) |

第 1 天先读「提示原则」的第 2.1 节，可选跑一段中文练习，再回到当天的三条业务流程。完整课程的其余章节可以从 [Datawhale 原课程目录](https://github.com/datawhalechina/llm-cookbook/tree/main/content/%E5%BF%85%E4%BF%AE%E4%B8%80-Prompt%20Engineering%20For%20Developers)打开。

三份 DeepSeek 版来自 [Datawhale LLM Cookbook](https://github.com/datawhalechina/llm-cookbook)，第 2、3 章译者为邹雨衡，第 5 章译者为长琴。原课程为吴恩达与 OpenAI 的 [ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/)。改编更新了 Jupyter 安装步骤和 SDK 初始化，清除了旧执行输出，并修正了第 2 章示例的续行空格。按原作的 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 发布，来源也记录在各 Notebook 内。

## 其他视频的文字和代码资料

标为「同课」的资料能按课程或分集对照，其中学习者整理已在链接中标明。「同主题」对应当天的学习目标，可以和视频一起查阅。

| 日计划 | 视频或选看内容 | 对应关系 | 阅读和代码入口 |
| --- | --- | --- | --- |
| [1/2](../weeks/week-01/day-02.md) | 跟李沐学 AI · Transformer 论文精读（选看） | 同主题中文教材 | [Hugging Face · Transformer 章节，中文](https://huggingface.co/learn/llm-course/zh-CN/chapter1/4) |
| [5/1](../weeks/week-05/day-01.md) | Datawhale RAG 专题 4.2 | 同主题中文教材 | [All-in-RAG · RAG 简介](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter1/01_RAG_intro.md) |
| [5/3](../weeks/week-05/day-03.md)、[6/1](../weeks/week-06/day-01.md)、[6/2](../weeks/week-06/day-02.md)、[6/4](../weeks/week-06/day-04.md)、[6/6](../weeks/week-06/day-06.md) | 黑马 Python RAG 与 Agent P46、P49–52 | 同课学习者代码 | [同课学习者 · 黑马课程代码目录](https://github.com/shangxiang0907/HeiMa-AI-LLM-RAG-Agent-Dev#readme) · [同课学习者 · 文档入库与检索代码](https://github.com/shangxiang0907/HeiMa-AI-LLM-RAG-Agent-Dev/blob/main/zhisaotong_agent/src/zhisaotong_agent/rag/vector_store.py) · [同课学习者 · 智扫通 RAG 服务代码](https://github.com/shangxiang0907/HeiMa-AI-LLM-RAG-Agent-Dev/blob/main/zhisaotong_agent/src/zhisaotong_agent/rag/rag_service.py) |
| [5/4](../weeks/week-05/day-04.md)、[7/4](../weeks/week-07/day-04.md)、[7/5](../weeks/week-07/day-05.md)、[8/1](../weeks/week-08/day-01.md)、[8/5](../weeks/week-08/day-05.md) | AI_Julie 分块、RRF、重排和 RAGAS | 同主题中文教材 | [All-in-RAG · 文本分块](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter2/05_text_chunking.md) · [All-in-RAG · 混合检索与 RRF](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter4/11_hybrid_search.md) · [All-in-RAG · 检索进阶与重排序](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter4/15_advanced_retrieval_techniques.md) · [All-in-RAG · 评估工具与 Ragas 示例](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter6/19_common_tools.md) |
| [9/2](../weeks/week-09/day-02.md)、[10/6](../weeks/week-10/day-06.md)、[12/3](../weeks/week-12/day-03.md) | Hello-Agents 第四章上集 ReAct | 同一教材与配套代码 | [Hello-Agents · 第四章 4.2 ReAct](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/%E7%AC%AC%E5%9B%9B%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md#42-react) · [Hello-Agents · 第四章代码目录](https://github.com/datawhalechina/hello-agents/tree/main/code/chapter4) |
| [10/1](../weeks/week-10/day-01.md) | 从零开始写一个 MCP 第 1 集 | 同主题官方资料 | [MCP 官方 · 架构概览，英文](https://modelcontextprotocol.io/docs/learn/architecture) · [MCP Python SDK · 最小服务端和客户端，英文](https://github.com/modelcontextprotocol/python-sdk#readme) |
| [13/1](../weeks/week-13/day-01.md) | 尚硅谷 LangGraph P08–09 | 同课学习者课件与代码 | [同课学习者 · LangGraph 基础课件](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E8%AF%BE%E4%BB%B6/01-LangGraph%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8.md) · [同课学习者 · 图的最小 Notebook](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E4%BB%A3%E7%A0%81/langgraph/chapter01/01_graph.ipynb) |
| [14/1](../weeks/week-14/day-01.md)、[14/2](../weeks/week-14/day-02.md)、[14/4](../weeks/week-14/day-04.md) | 尚硅谷 LangGraph P65、P71、P73、P86 | 同课学习者课件与代码 | [同课学习者 · 持久化与恢复课件](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E8%AF%BE%E4%BB%B6/03-LangGraph%E6%8C%81%E4%B9%85%E5%8C%96%E4%B8%8E%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86.md) · [同课学习者 · PostgreSQL 检查点 Notebook](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E4%BB%A3%E7%A0%81/langgraph/chapter03/03_in_pgSQL.ipynb) · [同课学习者 · 错误恢复 Notebook](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E4%BB%A3%E7%A0%81/langgraph/chapter03/07_fix_error.ipynb) · [同课学习者 · 人工介入 Notebook](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E4%BB%A3%E7%A0%81/langgraph/chapter04/01_HITL.ipynb) |
| [18/1](../weeks/week-18/day-01.md)、[18/3](../weeks/week-18/day-03.md) | OpenTelemetry 追踪与上下文传播 | 同主题官方文档 | [OpenTelemetry · 可观测性入门，中文](https://opentelemetry.io/zh/docs/concepts/observability-primer/) · [OpenTelemetry · 上下文传播，中文](https://opentelemetry.io/zh/docs/concepts/context-propagation/) · [OpenTelemetry · Python 跨服务传播示例，英文](https://opentelemetry.io/docs/languages/python/propagation/) |
| [18/4](../weeks/week-18/day-04.md) | 肖恩君 Agent 可观测性与 Evals | 同主题埋点代码 | [OpenInference · AI 调用链埋点示例，英文](https://github.com/Arize-ai/openinference) |
| [20/1](../weeks/week-20/day-01.md)、[20/2](../weeks/week-20/day-02.md) | 尚硅谷 Docker P18–20 | 同主题官方文档与示例 | [Docker 官方 · Compose 快速开始，英文](https://docs.docker.com/compose/gettingstarted/) · [Docker 官方 · Compose 示例仓库，英文](https://github.com/docker/awesome-compose) |
| [21/5](../weeks/week-21/day-05.md) | Kubernetes 滚动更新与回滚 | 同主题官方中文文档 | [Kubernetes 官方 · 执行滚动更新，中文](https://kubernetes.io/zh-cn/docs/tutorials/kubernetes-basics/update/update-intro/) |
| [22/1](../weeks/week-22/day-01.md) | 企业可信 AI 治理 | 同主题中文文档 | [微软 · 负责任的 AI，中文](https://learn.microsoft.com/zh-cn/azure/well-architected/ai/responsible-ai) |
