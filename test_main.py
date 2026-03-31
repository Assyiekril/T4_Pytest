from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

auth_token = ""

test_user = {"username": "mahesa_tester", "password": "rahasia123", "role": "user"}
test_item = {"id": "1", "name": "Buku Web", "description": "Belajar FastAPI"}

def test_register_user():
    """Tugas: Alur Autentikasi (Register)"""
    response = client.post("/auth/register", json=test_user)
    assert response.status_code == 201
    assert response.json()["username"] == test_user["username"]

def test_login_user():
    """Tugas: Alur Autentikasi (Login)"""
    global auth_token
    response = client.post("/auth/login", json={"username": test_user["username"], "password": test_user["password"]})
    assert response.status_code == 200
    auth_token = response.json()["access_token"]

def test_create_item_crud():
    """Tugas: Endpoint CRUD Operasional (Create)"""
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post("/items/", json=test_item, headers=headers)
    assert response.status_code == 201
    assert response.json()["name"] == "Buku Web"

def test_rbac_access_denied():
    """Tugas: Pengujian RBAC (Access Denied)"""
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.delete("/admin/delete-all", headers=headers)

    assert response.status_code == 403
    assert response.json()["detail"] == "Access Denied! Hanya admin yang boleh mengakses."