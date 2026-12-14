# 第 2 周 · 第 3 天｜实现分类与字段抽取

[上一天](day-02.md) · [本周目录](README.md) · [下一天](day-04.md)

第 10 天 · 120 分钟

## 25 分钟｜学习

重看提示原则，把输出约束和例子写清楚。

- [Datawhale · LLM Cookbook](https://github.com/datawhalechina/llm-cookbook)

**阅读定位** · 看提示原则的结构化输出，以及「推断」里的信息提取。[DeepSeek Notebook · 提示原则](../../resources/notebooks/02-guidelines-deepseek.ipynb) · [DeepSeek Notebook · 推断与信息提取](../../resources/notebooks/05-inferring-deepseek.ipynb)

## 80 分钟｜动手实践

用 15 条基线样本中的代表用例实现模型提示和服务端校验。字段缺失时返回固定的补问动作。

## 15 分钟｜验收和记录

- [ ] 三类合法请求能解析，缺字段有可解释的反馈。
- [ ] 记录本次的版本、结果和下一步需要解决的问题。
