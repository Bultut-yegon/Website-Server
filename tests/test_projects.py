def test_list_projects_empty(client):
    response = client.get("/api/v1/projects/")
    assert response.status_code == 200
    assert response.json() == []


def test_create_project_requires_auth(client):
    response = client.post("/api/v1/projects/", json={"title": "X", "summary": "Y"})
    assert response.status_code == 401


def test_project_not_found(client):
    response = client.get("/api/v1/projects/does-not-exist")
    assert response.status_code == 404
