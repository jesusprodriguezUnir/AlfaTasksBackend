import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_project():
    response = client.post("/projects", json={
        "name": "Nuevo Proyecto",
        "progress": 0,
        "deadline": "2025-12-31",
        "status": "active"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Nuevo Proyecto"
    assert data["progress"] == 0
    assert data["status"] == "active"
    assert "id" in data

def test_get_projects():
    response = client.get("/projects")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_project():
    response = client.post("/projects", json={
        "name": "Proyecto a Actualizar",
        "progress": 10,
        "deadline": "2025-11-30",
        "status": "pending"
    })
    project_id = response.json()["id"]
    response = client.put(f"/projects/{project_id}", json={
        "name": "Proyecto Actualizado",
        "progress": 50,
        "deadline": "2025-10-31",
        "status": "completed"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Proyecto Actualizado"
    assert data["progress"] == 50
    assert data["status"] == "completed"

def test_delete_project():
    response = client.post("/projects", json={
        "name": "Proyecto a Eliminar",
        "progress": 0,
        "deadline": "2025-09-30",
        "status": "pending"
    })
    project_id = response.json()["id"]
    response = client.delete(f"/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["ok"] is True
    response = client.get(f"/projects/{project_id}")
    assert response.status_code == 404
