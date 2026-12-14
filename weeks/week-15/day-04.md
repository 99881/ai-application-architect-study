# 第 15 周 · 第 4 天｜处理下游成功后响应丢失

[上一天](day-03.md) · [本周目录](README.md) · [下一天](day-05.md)

第 102 天 · 120 分钟

## 25 分钟｜学习

重读重试模式，重点关注调用是否可能已生效。

- [微软 · 重试模式](https://learn.microsoft.com/zh-cn/azure/architecture/patterns/retry)
- [微软 · 幂等使用者模式](https://learn.microsoft.com/zh-cn/azure/architecture/patterns/idempotent-consumer)

## 80 分钟｜动手实践

让模拟下游成功保存后丢弃一次响应。应用把结果标成待核查，按幂等键查询下游结果，再更新本地任务。

## 15 分钟｜验收和记录

- [ ] 轨迹证明结果未知时先查询，已有工单得到恢复。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
