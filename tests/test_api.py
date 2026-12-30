from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_validation_endpoint(monkeypatch):
    # Avoid external network calls in API unit tests.
    from app import services
    monkeypatch.setattr(services, "get_company_details", lambda cin: None)

    response = client.post(
        "/api/validate",
        json={"identifiers": [
            "L17110MH1973PLC019786",
            "AAA-1234",
            "INVALID123",
            "",
        ]},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["total"] == 3
    assert payload["valid"] == 2
    assert payload["invalid"] == 1
