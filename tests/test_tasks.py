import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_task():
    response = client.post("/tasks", json={
        "title": "Test Task",
        "completed": False,
        "priority": "high"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["priority"] == "high"
    assert data["completed"] is False
    assert "id" in data

def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_task():
    # Crear tarea primero
    response = client.post("/tasks", json={
        "title": "Update Me",
        "completed": False,
        "priority": "medium"
    })
    task_id = response.json()["id"]
    # Actualizar
    response = client.put(f"/tasks/{task_id}", json={
        "title": "Updated Task",
        "completed": True,
        "priority": "low"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["completed"] is True
    assert data["priority"] == "low"

def test_delete_task():
    response = client.post("/tasks", json={
        "title": "Delete Me",
        "completed": False,
        "priority": "low"
    })
    task_id = response.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["ok"] is True
    # Verificar que ya no existe
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404

def test_create_project():
    response = client.post("/projects", json={
        "name": "Test Project",
        "progress": 10,
        "deadline": "2025-12-31",
        "status": "active"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Project"
    assert data["progress"] == 10
    assert data["status"] == "active"
    assert "id" in data

def test_get_projects():
    response = client.get("/projects")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_project():
    response = client.post("/projects", json={
        "name": "Update Project",
        "progress": 20,
        "deadline": "2025-11-30",
        "status": "pending"
    })
    project_id = response.json()["id"]
    response = client.put(f"/projects/{project_id}", json={
        "name": "Updated Project",
        "progress": 50,
        "deadline": "2025-10-31",
        "status": "completed"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Project"
    assert data["progress"] == 50
    assert data["status"] == "completed"

def test_delete_project():
    response = client.post("/projects", json={
        "name": "Delete Project",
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
