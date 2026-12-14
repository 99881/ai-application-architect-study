# 第 3 周 · 第 1 天｜设计只改一个变量的实验

[上一天](../week-02/day-07.md) · [本周目录](README.md) · [下一天](day-02.md)

第 15 天 · 120 分钟

## 25 分钟｜学习

看模型选型、提示迭代中的对照方法。

- [微软 · AI 模型选型](https://learn.microsoft.com/zh-cn/azure/architecture/ai-ml/guide/choose-ai-model)
- [03 提示词迭代优化](https://www.bilibili.com/video/BV1yh411V7ge/)

**同课 Notebook** · 看迭代优化里的初始描述与长度限制，用来设计只改一项的实验。[DeepSeek Notebook · 迭代优化](../../resources/notebooks/03-iterative-deepseek.ipynb) · [Datawhale 原版](https://github.com/datawhalechina/llm-cookbook/blob/3c336be6dead390ce6f9472517663875cc4645d0/content/%E5%BF%85%E4%BF%AE%E4%B8%80-Prompt%20Engineering%20For%20Developers/3.%20%E8%BF%AD%E4%BB%A3%E4%BC%98%E5%8C%96%20Iterative.ipynb)

## 80 分钟｜动手实践

先选择对比两个模型或两套提示。冻结题集、契约和其他配置，定义任务判断、格式通过和响应耗时指标。

## 15 分钟｜验收和记录

- [ ] 一页对照方案，能逐项说明改动变量和评分口径。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
