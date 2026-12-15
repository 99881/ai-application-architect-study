# 实战快进路线

适合已经读完 [Datawhale《LLM Cookbook》必修一](https://github.com/datawhalechina/llm-cookbook/) 的学习者。从运行接口开始，用项目结果决定何时进入下一步。每次预留约 2 小时，满足验收即可往下做。

[参考项目](../examples/week-01/README.md) · [完整 24 周目录](../README.md#24-周目录)

| 次序 | 这次做什么 | 结束时手里有什么 |
| --- | --- | --- |
| 第 1 次 | 启动 DeepSeek 版 FastAPI，试制度、查单、报修各一条。读懂「模型返回分类，Python 决定下一步」的边界。 | 三份结构化响应，能指出分类与动作各在哪里产生。 |
| 第 2 次 | 直接用已填好的 15 条 CSV 跑规则与模型对照，查看哪几条分类不同。 | 第一份评测 CSV，能解释一条分歧和一次调用的耗时。 |
| 第 3 次 | 同一批用例跑 v2，只增添提示词里的少样本示例。再做一次错误输出测试。 | v1/v2 对照结论，能说明改进与退化各出现在哪些用例，接口能拦下不合法输出。 |
| 达标后 | 进入 [第 5 周 RAG](week-05/README.md)，先做一份报修制度、一个能引用条款的回答。遇到需要选型记录时查 [第 4 周](week-04/README.md)。 | 第一条有来源的制度答案，然后再扩文档、加对照与权限用例。 |

## 第 1 次｜跑通真实模型

先下载并保留仓库目录结构。在仓库根目录开本机终端，可以整段复制：

~~~bash
cd examples/week-01
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
~~~

在同一个终端执行下方命令，然后输入你的 DeepSeek API Key 并回车。终端隐藏输入，Key 留在当前终端的环境中。

~~~bash
printf 'DeepSeek API Key: '; read -rs DEEPSEEK_API_KEY; printf '\n'; export DEEPSEEK_API_KEY
~~~

~~~bash
python -m uvicorn deepseek_app:app --host 127.0.0.1 --port 8000
~~~

在本机打开 [接口文档](http://127.0.0.1:8000/docs)，展开 `POST /api/intent`，点 **Try it out**。把下面的消息逐条放进请求体的 `message` 并点击 **Execute**。

| 请求消息 | 预期分类 | 应用给出的下一步 |
| --- | --- | --- |
| 显示器坏了，报修要填什么？ | `POLICY_QA` | `READ_POLICY` |
| 帮我查 FW-1001 到哪了？ | `LOOKUP_TICKET` | `LOOKUP_OWN_TICKET` |
| 显示器无法开机，帮我报修。 | `CREATE_TICKET` | `PREPARE_TICKET_DRAFT` |

可直接复制的请求体示例：

~~~json
{"message": "帮我查 FW-1001 到哪了？"}
~~~

把实际输出与上表对照。出现分类差异时，把该条留给下一次评测。当前接口只做意图分类并返回建议动作。工单归属、草稿确认和执行由应用逻辑校验，练习可先看 [第 1 周已填流程表](../examples/week-01/docs/day-01-scope.md)和[规则基线](../examples/week-01/run_baseline.py)。结束接口运行时按 `Ctrl+C`。

[接口代码](../examples/week-01/deepseek_app.py) · [DeepSeek 中文接入](https://api-docs.deepseek.com/zh-cn/) · [JSON 输出说明](https://api-docs.deepseek.com/zh-cn/guides/json_mode/)

## 第 2 次｜跑 15 条分类评测

在激活虚拟环境并有 Key 的终端执行：

~~~bash
python run_model_eval.py --prompt v1
~~~

打开生成的 `eval/model-v1.csv`，对照 `expected_category`、`rule_category` 和 `model_category`。先看 Q03「资产标签编号」的说法有没有分对，再找一条模型和规则结果不同的样本，写一句原因。

命令发出 15 次 API 请求。若遇到鉴权、限流或网络故障，先处理调用问题再复跑。CSV 记录的是**意图分类**。权限、转人工和提交确认的业务结果继续使用 [业务基线 CSV](../examples/week-01/eval/baseline-v1.csv)核对。

[15 条用例](../examples/week-01/eval/cases-v1.csv) · [评测脚本](../examples/week-01/run_model_eval.py)

## 第 3 次｜做一次对照实验和失败验证

~~~bash
python run_model_eval.py --prompt v2
python -m pytest -q
~~~

v2 只在同一个提示词末尾增加少样本例子。比较 `eval/model-v1.csv` 和 `eval/model-v2.csv`，重点看通过数和哪几条变了。分类对比只用于当前的小样本集，发布前再用新写的样本验证。接口测试包含非法分类的模拟响应，预期 HTTP `502`。这些测试可以在本机离线复跑。

完成这三项后，直接开始 [RAG 文档到引用链路](week-05/day-01.md)。之后要补服务稳定性、评测细节或架构选型时，回查对应周的材料。
