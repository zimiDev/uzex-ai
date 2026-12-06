"""Exercise the registry API without making any LLM provider calls."""

from collections import OrderedDict, defaultdict, deque

from fastapi.testclient import TestClient

from app import main


def test_ask_returns_registry_evidence_in_offline_mode(monkeypatch, tmp_path):
    monkeypatch.setenv("UZEX_FAKE_LLM", "1")
    monkeypatch.setattr(main, "_planner", None)
    monkeypatch.setattr(main, "_verifier", None)
    monkeypatch.setattr(main, "_cache", OrderedDict())
    monkeypatch.setattr(main, "_sessions", defaultdict(lambda: deque(maxlen=6)))
    monkeypatch.setattr(main, "_hits", defaultdict(deque))
    monkeypatch.setattr(main, "LOG_DIR", str(tmp_path))

    with TestClient(main.app) as client:
        response = client.post(
            "/api/ask",
            json={
                "question": "2025 yilda paxta jami qancha tonna sotilgan?",
                "language": "uz",
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["session_id"]
    assert payload["sql"]
    assert payload["columns"]
    assert payload["n_rows"] == len(payload["rows"]) == 1
