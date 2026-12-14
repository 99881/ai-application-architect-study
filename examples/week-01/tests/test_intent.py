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
