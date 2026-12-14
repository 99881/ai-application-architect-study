# 第 1 周 · 第 5 天｜跑通一个固定响应接口

[上一天](day-04.md) · [本周目录](README.md) · [下一天](day-06.md)

第 5 天 · 120 分钟

## 25 分钟｜学习

看 FastAPI 的 TestClient 最小用例。写下一个正常请求和一个空消息请求，以及你期望接口返回的结果。

- [FastAPI · 测试](https://fastapi.tiangolo.com/zh/tutorial/testing/)

## 80 分钟｜动手实践

用 Python 3.12 创建练习环境，用 FastAPI 写 POST /api/intent。请求接收用 Pydantic 校验的非空 message，响应返回固定的 category、next_step 和 needs_clarification。用 pytest 和 TestClient 断言一条正常请求的响应字段，以及一条空消息请求的校验错误。

## 15 分钟｜验收和记录

- [ ] 按启动说明能请求接口，正常和错误响应均有例子。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
