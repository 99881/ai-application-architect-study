# 第 7 周 · 第 4 天｜验证混合检索和 RRF

[上一天](day-03.md) · [本周目录](README.md) · [下一天](day-05.md)

第 46 天 · 120 分钟

## 25 分钟｜学习

看 02.8 RRF 和混合检索说明，理解融合来自两条召回路径。

- [AI_Julie · AI 工程师-RAG 合集，从 05.2 进入](https://www.bilibili.com/video/BV1dfTu6uE4L/)
- [阿里云 · 知识库混合检索与 Rerank](https://help.aliyun.com/zh/tablestore/table-store-service/knowledge-storage-retrieval)

**同主题中文笔记** · [All-in-RAG · 混合检索与 RRF](https://github.com/datawhalechina/all-in-rag/blob/main/docs/chapter4/11_hybrid_search.md)

## 80 分钟｜动手实践

用关键词与向量的已有结果做融合。冻结候选及 Top K，比较只用单路和使用融合后的命中位置。

## 15 分钟｜验收和记录

- [ ] 三种检索方案可复算的 Hit@K 与耗时对照。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
