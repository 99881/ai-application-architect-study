# 第 10 周 · 第 2 天｜封装工单查询逻辑

[上一天](day-01.md) · [本周目录](README.md) · [下一天](day-03.md)

第 65 天 · 120 分钟

## 25 分钟｜学习

打开 MCP 服务端教程的 Python 示例，弄清函数签名如何成为工具的输入契约。今天先实现并测通 Python 查询函数，下一天再注册为 MCP Tool。

- [MCP · 构建服务端，选 Python](https://modelcontextprotocol.io/docs/develop/build-server)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 80 分钟｜动手实践

用 Pydantic 定义工单编号输入和查询结果。实现 Python 查询函数，从测试会话取得身份并调用第 1 天搭好的 FastAPI 模拟服务。用 pytest 验证本人查询、无权查询和无记录三类结果。

## 15 分钟｜验收和记录

- [ ] 能直接调用工具函数并断言正常与异常。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
