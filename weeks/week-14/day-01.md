# 第 14 周 · 第 1 天｜确定持久化检查点

[上一天](../week-13/day-07.md) · [本周目录](README.md) · [下一天](day-02.md)

第 92 天 · 120 分钟

## 25 分钟｜学习

看 P65 和持久化文档，了解检查点应保存哪些状态。

- [LangGraph · 持久化执行，社区中文译文](https://docs.langchain.org.cn/oss/python/langgraph/durable-execution)
- [尚硅谷 · LangGraph 智能体项目实战](https://www.bilibili.com/video/BV1z3NY66EY1/)

**同课跟练课件和 Notebook** · [同课学习者 · 持久化与恢复课件](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E8%AF%BE%E4%BB%B6/03-LangGraph%E6%8C%81%E4%B9%85%E5%8C%96%E4%B8%8E%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86.md) · [同课学习者 · PostgreSQL 检查点 Notebook](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E4%BB%A3%E7%A0%81/langgraph/chapter03/03_in_pgSQL.ipynb)

## 80 分钟｜动手实践

在状态图上标出等待确认和工具完成。为每个点记录任务 ID、状态版本、待执行步骤、结果及确认关联。

## 15 分钟｜验收和记录

- [ ] 两种检查点的字段和恢复起点清楚。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
