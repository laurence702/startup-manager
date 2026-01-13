from fastapi.testclient import TestClient

def test_create_user(client: TestClient, test_db):
    response = client.post(
        "/users/",
        json={"email": "test@example.com", "password": "password123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data

def test_login_user(client: TestClient, test_db):
    # First create user
    client.post(
        "/users/",
        json={"email": "test@example.com", "password": "password123"},
    )
    # Then login
    response = client.post(
        "/token",
        data={"username": "test@example.com", "password": "password123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
