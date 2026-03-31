from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel

app = FastAPI()

fake_users_db = {}
fake_items_db = {}

class User(BaseModel):
    username: str
    password: str
    role: str = "user"

class Item(BaseModel):
    id: str
    name: str
    description: str

def get_token(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Butuh Token")
    return authorization.replace("Bearer ", "")

@app.post("/auth/register", status_code=201)
def register(user: User):
    fake_users_db[user.username] = user
    return {"username": user.username, "message": "Berhasil daftar"}

@app.post("/auth/login")
def login(user_data: dict):
    username = user_data.get("username")
    if username in fake_users_db and fake_users_db[username].password == user_data.get("password"):
        role = fake_users_db[username].role
        return {"access_token": f"token-{username}-{role}"}
    raise HTTPException(status_code=401, detail="Login Gagal")

@app.post("/items/", status_code=201)
def create_item(item: Item, token: str = Depends(get_token)):
    fake_items_db[item.id] = item
    return item

@app.get("/items/{item_id}")
def read_item(item_id: str, token: str = Depends(get_token)):
    if item_id in fake_items_db:
        return fake_items_db[item_id]
    raise HTTPException(status_code=404, detail="Item tidak ditemukan")

@app.delete("/admin/delete-all")
def delete_all_admin(token: str = Depends(get_token)):
    if not token.endswith("-admin"):
        raise HTTPException(status_code=403, detail="Access Denied! Hanya admin yang boleh mengakses.")
    fake_users_db.clear()
    return {"message": "Semua user dihapus"}