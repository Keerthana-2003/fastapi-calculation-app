# tests/test_users.py
import pytest

def test_register_and_login(client):
    # register
    payload = {"username": "testuser", "email": "test@example.com", "password": "secret123"}
    r = client.post("/users/register", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"

    # login - here we reuse username field; login function expects username or email in username
    login_payload = {"username": "testuser", "email": "test@example.com", "password": "secret123"}
    r2 = client.post("/users/login", json=login_payload)
    assert r2.status_code == 200
    token_data = r2.json()
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"
