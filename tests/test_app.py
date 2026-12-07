from app import app


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_index():
    client = app.test_client()
    resp = client.get("/")
    data = resp.get_json()
    assert resp.status_code == 200
    assert data["status"] == "running"
