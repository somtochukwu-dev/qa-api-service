import pytest

@pytest.mark.parametrize("payload,status", [
    ({"name": "Alice", "email": "alice@test.com"}, 200),
    ({"name": "Bob"}, 400),
    ({"name": "Charlie", "email": "not-an-email"}, 400),
])
def test_create_user(client, payload, status):
    resp = client.post("/users", json=payload)
    assert resp.status_code == status

def test_create_user_empty_body(client):
    resp = client.post("/users", json={})
    assert resp.status_code == 400
    assert "error" in resp.get_json()
