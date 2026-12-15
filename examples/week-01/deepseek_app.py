import os
from typing import Literal

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict

from app import IntentRequest, IntentResponse


MODEL = "deepseek-flash"
CHAT_URL = "https://api.deepseek.com/chat/completions"
TIMEOUT_SECONDS = 20.0

Category = Literal["POLICY_QA", "LOOKUP_TICKET", "CREATE_TICKET", "UNKNOWN"]
NEXT_STEP = {
    "POLICY_QA": "READ_POLICY",
    "LOOKUP_TICKET": "LOOKUP_OWN_TICKET",
    "CREATE_TICKET": "PREPARE_TICKET_DRAFT",
    "UNKNOWN": "ASK_FOR_INFO",
}

_BASE_PROMPT = """给企业 IT 服务台的员工问题分配一个分类。
POLICY_QA 为报修制度、申请资格或必填信息问题。
LOOKUP_TICKET 为查询已有工单或处理进度。
CREATE_TICKET 为发起、确认或取消一次新报修。
含义不清楚时用 UNKNOWN。
只输出形如 {"category":"POLICY_QA"} 的 JSON 对象，不要添加其他字段。"""
PROMPTS = {
    "v1": _BASE_PROMPT,
    "v2": _BASE_PROMPT + """
用下面例子区分相近的意图：
“登记维修时需要设备标签吗” → POLICY_QA
“我的维修申请现在到哪一步” → LOOKUP_TICKET
“会议室投影坏了，请登记维修” → CREATE_TICKET""",
}


class ModelIntent(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: Category


class InvalidModelResponse(ValueError):
    pass


def classify(client: httpx.Client, api_key: str, message: str, prompt_version: str) -> Category:
    response = client.post(
        CHAT_URL,
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": PROMPTS[prompt_version]},
                {"role": "user", "content": message},
            ],
            "response_format": {"type": "json_object"},
            "thinking": {"type": "disabled"},
            "temperature": 0,
            "max_tokens": 128,
        },
    )
    response.raise_for_status()
    try:
        content = response.json()["choices"][0]["message"]["content"]
        return ModelIntent.model_validate_json(content).category
    except (ValueError, KeyError, IndexError, TypeError) as exc:
        raise InvalidModelResponse("模型返回缺失或不符合分类字段约定") from exc


app = FastAPI(title="IT 服务助手 · DeepSeek 意图分类")


@app.post("/api/intent", response_model=IntentResponse)
def detect_intent(request: IntentRequest) -> IntentResponse:
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="请设置 DEEPSEEK_API_KEY")

    try:
        with httpx.Client(timeout=TIMEOUT_SECONDS) as client:
            category = classify(client, api_key, request.message, prompt_version="v1")
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="模型请求超时") from exc
    except InvalidModelResponse as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="模型服务调用失败") from exc

    return IntentResponse(
        category=category,
        next_step=NEXT_STEP[category],
        needs_clarification=category == "UNKNOWN",
    )
