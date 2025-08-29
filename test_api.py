import httpx

BASE_URL = "http://127.0.0.1:8000"

def crear_tarea():
    payload = {
        "title": "Primera tarea de prueba",
        "completed": False,
        "priority": "high"
    }
    response = httpx.post(f"{BASE_URL}/tasks", json=payload)
    print("Crear tarea:", response.status_code, response.json())
    return response.json()["id"]

def obtener_tarea(task_id):
    response = httpx.get(f"{BASE_URL}/tasks/{task_id}")
    print("Obtener tarea:", response.status_code, response.json())

def borrar_tarea(task_id):
    response = httpx.delete(f"{BASE_URL}/tasks/{task_id}")
    print("Borrar tarea:", response.status_code, response.json())

if __name__ == "__main__":
    task_id = crear_tarea()
    obtener_tarea(task_id)
    borrar_tarea(task_id)
