# 第 11 周 · 第 3 天｜实现确认后的提交工具

[上一天](day-02.md) · [本周目录](README.md) · [下一天](day-04.md)

第 73 天 · 120 分钟

## 25 分钟｜学习

看工作流如何接收用户确认，理解应用层在调用 Python 提交函数前需要重新校验的条件。

- [Dify · 人工介入](https://docs.dify.ai/zh/cloud/use-dify/nodes/human-input)
- [FastAPI · 测试](https://fastapi.tiangolo.com/zh/tutorial/testing/)

## 80 分钟｜动手实践

在 FastAPI 服务中实现 Python 提交函数，调用前校验身份、权限、确认状态和草稿版本。用模拟下游验证有效确认后创建工单，旧版本确认时进入重新确认流程。

## 15 分钟｜验收和记录

- [ ] 经确认的一条申请可生成模拟工单，日志能回放。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
