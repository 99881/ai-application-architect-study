# 第 14 周 · 第 2 天｜实现等待确认时可恢复

[上一天](day-01.md) · [本周目录](README.md) · [下一天](day-03.md)

第 93 天 · 120 分钟

## 25 分钟｜学习

看 P86 的人工介入演示，关注中断后继续执行的边界。

- [Dify · 人工介入](https://docs.dify.ai/zh/cloud/use-dify/nodes/human-input)
- [尚硅谷 · LangGraph 智能体项目实战](https://www.bilibili.com/video/BV1z3NY66EY1/)

**同课跟练 Notebook** · [同课学习者 · 人工介入 Notebook](https://github.com/xbsheng/atguigu-note/blob/main/langgraph/%E4%BB%A3%E7%A0%81/langgraph/chapter04/01_HITL.ipynb)

## 80 分钟｜动手实践

让流程停在等待确认，保存任务并返回等待状态。启动新进程读取同一任务，检查下一步是否仍然等待确认。

## 15 分钟｜验收和记录

- [ ] 有前后两条轨迹证明进程重启能恢复等待状态。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
