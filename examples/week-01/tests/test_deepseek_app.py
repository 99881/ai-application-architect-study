import json
from unittest.mock import patch

import httpx
from fastapi.testclient import TestClient

import deepseek_app


def test_classify_sends_only_user_message_and_validates_category():
    def respond(request):
        data = json.loads(request.content)
        assert data["model"] == "deepseek-flash"
        assert data["response_format"] == {"type": "json_object"}
        assert data["messages"][1] == {"role": "user", "content": "帮我查 FW-1001"}
        return httpx.Response(200, json={
            "choices": [{"message": {"content": '{"category":"LOOKUP_TICKET"}'}}]
        })

    with httpx.Client(transport=httpx.MockTransport(respond)) as client:
        assert deepseek_app.classify(client, "local-test", "帮我查 FW-1001", "v1") == "LOOKUP_TICKET"


def test_route_maps_category_to_fixed_next_step():
    def respond(_request):
        return httpx.Response(200, json={
            "choices": [{"message": {"content": '{"category":"CREATE_TICKET"}'}}]
        })

    mocked_client = httpx.Client(transport=httpx.MockTransport(respond))
    api_client = TestClient(deepseek_app.app)
    with patch.dict("os.environ", {"DEEPSEEK_API_KEY": "local-test"}):
        with patch.object(deepseek_app.httpx, "Client", return_value=mocked_client):
            response = api_client.post("/api/intent", json={"message": "帮我报修"})
    assert response.status_code == 200
    assert response.json() == {
        "category": "CREATE_TICKET",
        "next_step": "PREPARE_TICKET_DRAFT",
        "needs_clarification": False,
    }


def test_route_rejects_invalid_model_json():
    def respond(_request):
        return httpx.Response(200, json={
            "choices": [{"message": {"content": '{"category":"UNSUPPORTED"}'}}]
        })

    mocked_client = httpx.Client(transport=httpx.MockTransport(respond))
    api_client = TestClient(deepseek_app.app)
    with patch.dict("os.environ", {"DEEPSEEK_API_KEY": "local-test"}):
        with patch.object(deepseek_app.httpx, "Client", return_value=mocked_client):
            response = api_client.post("/api/intent", json={"message": "帮我报修"})
    assert response.status_code == 502
    assert response.json()["detail"] == "模型返回缺失或不符合分类字段约定"
