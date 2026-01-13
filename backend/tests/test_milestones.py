from fastapi.testclient import TestClient

def test_create_milestone(client: TestClient, test_db):
    # Register and Login
    client.post("/users/", json={"email": "mile@example.com", "password": "password"})
    login_res = client.post("/token", data={"username": "mile@example.com", "password": "password"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create Idea
    idea_res = client.post("/ideas/", json={"title": "Milestone Idea"}, headers=headers)
    assert idea_res.status_code == 200
    idea_id = idea_res.json()["id"]

    # Create Milestone
    mile_res = client.post(
        f"/ideas/{idea_id}/milestones/",
        json={"title": "First Milestone", "due_date": "2024-12-31T23:59:59"},
        headers=headers
    )
    assert mile_res.status_code == 200
    mile_data = mile_res.json()
    assert mile_data["title"] == "First Milestone"
    assert mile_data["idea_id"] == idea_id
    assert mile_data["completed"] == False

def test_get_milestones(client: TestClient, test_db):
    # Register and Login
    client.post("/users/", json={"email": "mile2@example.com", "password": "password"})
    login_res = client.post("/token", data={"username": "mile2@example.com", "password": "password"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create Idea
    idea_res = client.post("/ideas/", json={"title": "Milestone Idea 2"}, headers=headers)
    idea_id = idea_res.json()["id"]

    # Create Milestones
    client.post(f"/ideas/{idea_id}/milestones/", json={"title": "M1"}, headers=headers)
    client.post(f"/ideas/{idea_id}/milestones/", json={"title": "M2"}, headers=headers)

    # Get Milestones
    res = client.get(f"/ideas/{idea_id}/milestones/", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert len(data) == 2

def test_milestone_ownership(client: TestClient, test_db):
    # User 1
    client.post("/users/", json={"email": "u1@example.com", "password": "password"})
    token1 = client.post("/token", data={"username": "u1@example.com", "password": "password"}).json()["access_token"]
    headers1 = {"Authorization": f"Bearer {token1}"}
    idea1 = client.post("/ideas/", json={"title": "Idea 1"}, headers=headers1).json()

    # User 2
    client.post("/users/", json={"email": "u2@example.com", "password": "password"})
    token2 = client.post("/token", data={"username": "u2@example.com", "password": "password"}).json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    # User 2 tries to add milestone to Idea 1 -> Should fail (404 Idea not found)
    res = client.post(
        f"/ideas/{idea1['id']}/milestones/",
        json={"title": "Intruder Milestone"},
        headers=headers2
    )
    assert res.status_code == 404
