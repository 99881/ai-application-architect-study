# 第 1 周 · 第 5 天｜用 Python 跑通第一个 HTTP 接口

[上一天](day-04.md) · [本周目录](README.md) · [项目说明](../../project/README.md) · [下一天](day-06.md)

**用时 120 分钟。今天交付 `app.py`、`requirements.txt` 和 `tests/test_intent.py`。** 用第 3 天的 L01「帮我查 FW-1001 到哪了？」当输入，在本机搭一个 IT 服务助手的接口。固定响应只练习接口的输入、输出和错误处理。第一轮业务结果在第 4 天的规则基线中记录，模型在第 2 周接入。

**可直接使用的参考文件** · [完整 FastAPI 代码](../../examples/week-01/app.py) · [依赖清单](../../examples/week-01/requirements.txt) · [两条接口测试](../../examples/week-01/tests/test_intent.py)。代码已建好，按[运行说明](../../examples/week-01/README.md#启动接口和运行测试)整段复制命令即可。

## 25 分钟｜学习

读 FastAPI 的「第一步」和「测试」开头。找出 HTTP 路径、请求字段、响应字段以及测试里的三个步骤：发请求、看状态码、核对响应体。

[FastAPI · 第一步](https://fastapi.tiangolo.com/zh/tutorial/first-steps/) · [FastAPI · 测试](https://fastapi.tiangolo.com/zh/tutorial/testing/) · [Python · 虚拟环境](https://docs.python.org/zh-cn/3/library/venv.html)

## 80 分钟｜动手实践

### 0–20 分钟｜准备 Python 环境

打开 macOS 终端，进入本周一直使用的练习目录。在目录下建立 `requirements.txt`：

~~~text
fastapi
pydantic
uvicorn
httpx
pytest
~~~

然后运行：

~~~bash
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p tests
~~~

第一条命令应显示 `Python 3.12.x`。全部练习文件都放在同一个目录，后续启动服务也从这个目录执行。

### 20–50 分钟｜用 FastAPI 定义请求与返回

把下面的代码保存为 `app.py`。Pydantic 会先去掉消息首尾的空白并检查是否仍有文字。这个接口的 `next_step` 表示建议的下一步。业务上的工单归属和状态由后续服务处理。

~~~python
from typing import Annotated

from fastapi import FastAPI
from pydantic import BaseModel, StringConstraints

app = FastAPI()


class IntentRequest(BaseModel):
    message: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class IntentResponse(BaseModel):
    category: str
    next_step: str
    needs_clarification: bool


@app.post("/api/intent", response_model=IntentResponse)
def detect_intent(request: IntentRequest) -> IntentResponse:
    return IntentResponse(
        category="LOOKUP_TICKET",
        next_step="LOOKUP_OWN_TICKET",
        needs_clarification=False,
    )
~~~

### 50–70 分钟｜用 pytest 写两条接口测试

保存为 `tests/test_intent.py`。第一条锁定成功响应结构，第二条检查只有空格的文本会被拒绝。

~~~python
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_lookup_intent_returns_fixed_response():
    response = client.post("/api/intent", json={"message": "帮我查 FW-1001 到哪了？"})

    assert response.status_code == 200
    assert response.json() == {
        "category": "LOOKUP_TICKET",
        "next_step": "LOOKUP_OWN_TICKET",
        "needs_clarification": False,
    }


def test_empty_message_returns_422():
    response = client.post("/api/intent", json={"message": "   "})

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "message"]
~~~

运行 `python -m pytest -q`，预期看到 `2 passed`。

### 70–80 分钟｜从另一个终端发一次请求

先在当前终端执行 `python -m uvicorn app:app --host 127.0.0.1 --port 8000`。服务启动后，在另一个终端运行：

~~~bash
curl -sS -X POST http://127.0.0.1:8000/api/intent \
  -H 'Content-Type: application/json' \
  -d '{"message":"帮我查 FW-1001 到哪了？"}'
~~~

预期返回包含 `LOOKUP_TICKET`、`LOOKUP_OWN_TICKET` 和 `false` 的 JSON。记下返回后，在启动服务的终端按 `Ctrl+C` 停止。

## 15 分钟｜验收和记录

- [ ] 正常请求返回 200，三项 JSON 字段与例子一致。
- [ ] 空白消息返回 422，报错定位到 `message`。
- [ ] 保存三份文件，记录测试结果和本机启动命令，第 6 天会把它们整理进项目说明。

[继续第 6 天，整理可复现的项目说明](day-06.md)
