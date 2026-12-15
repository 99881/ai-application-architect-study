# 第 1 周｜可运行的参考项目

这套文件已经填好。每天打开对应的文档、核对例子或运行命令即可开始。实战场景是虚构的企业 IT 服务助手，完整练习使用 Python 3.12、本地样本和固定接口响应。

[第 1 周日计划](../../weeks/week-01/README.md) · [项目背景](../../project/README.md) · [报修制度原文样本](../../project/fixtures/it-policy-01-v2.md)

已经完成提示词基础阅读时，可以直接跑[实战快进路线](../../weeks/FAST-TRACK.md)，用本目录的 DeepSeek 接口和评测脚本进入实战。

## 按天打开

| 日期 | 已备好的文件 | 拿来怎么用 |
| --- | --- | --- |
| 第 1 天 | [三条业务流程及验收示例](docs/day-01-scope.md) | 对照制度原文，在流程表里找到每条流程的数据来源和通过条件。 |
| 第 2 天 | [评分表与已填例题](docs/day-02-metrics.md) | 把表中两条查单结果手算一遍，看看为什么分类通过 2/2，业务只通过 1/2。 |
| 第 3 天 | [15 条完整用例 CSV](eval/cases-v1.csv) | 直接打开 CSV，先看 Q01、L03、C01 如何把用户原话变成可检查的结果。 |
| 第 4 天 | [基线脚本](run_baseline.py) · [已生成的基线结果](eval/baseline-v1.csv) | 运行脚本，查看 Q03 和 L05 分别为什么失败。 |
| 第 5 天 | [FastAPI 代码](app.py) · [依赖](requirements.txt) · [两条接口测试](tests/test_intent.py) | 按下方命令测试，再用本机浏览器发一条查单请求。 |
| 第 6 天 | [本页的运行说明](#第-4-天复跑规则基线) | 换个终端照着走一遍，确认有办法独立复现。 |
| 第 7 天 | [已填的复盘示例](docs/week-01-review.md) | 复查 5 条业务用例和 2 条接口测试，核对下周目标。 |

## 下载与打开

[下载整个学习仓库 ZIP](https://github.com/99881/ai-application-architect-study/archive/refs/heads/main.zip)，解压后打开 `examples/week-01/`。在这个目录开终端。也可以在已克隆的仓库根目录运行 `cd examples/week-01`。

保留仓库目录结构，基线脚本会从 `project/fixtures/` 读取第 1 天的报修制度。

## 第 4 天复跑规则基线

~~~bash
python3.12 run_baseline.py
~~~

终端会显示**分类正确 14/15、业务通过 13/15**。这条命令生成 `eval/baseline-run.csv`。可以用 VS Code、Numbers 或 Excel 打开，再与 [参考基线](eval/baseline-v1.csv)逐行比对。

用例表里 `precondition` 和 `expected_result` 使用 JSON 表示可检查的条件和证据。空对象 `{}` 表示没有额外的模拟条件。比如 L05 的前置条件有 `lookup_timeout`，C05 的草稿版本与确认版本不同。

## 启动接口和运行测试

下面整块可以复制到终端。首次安装依赖时需要联网。

~~~bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
~~~

预期两条测试通过。查单消息返回 `200` 和固定 JSON，空白消息返回 `422`。手工请求时，先启动服务。

~~~bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000
~~~

打开 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)，展开 `POST /api/intent`，点 **Try it out**，把请求体替换为以下内容，再点 **Execute**。

~~~json
{"message": "帮我查 FW-1001 到哪了？"}
~~~

成功响应中的 `next_step` 是 `LOOKUP_OWN_TICKET`。这是接口给出的固定下一步，业务场景的工单状态与权限结果在规则基线里核对。在服务终端按 `Ctrl+C` 可以停止。

## 第 7 天复盘

从 [参考周复盘](docs/week-01-review.md)核对 5 条业务用例和 2 条接口测试。你可以直接使用已经填好的文件作为对照，保留自己实际复跑的结果供第 2 周比较。
