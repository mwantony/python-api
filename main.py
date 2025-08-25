from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    id: int
    nome: str
    email: str

users_db = []

@app.get("/")
def home():
    return {"mensagem": "API Python com FastAPI funcionando!"}

@app.get("/users")
def listar_usuarios():
    return users_db

@app.post("/users")
def criar_usuario(user: User):
    users_db.append(user.dict())
    return {"mensagem": "Usuário criado com sucesso!", "usuario": user}

@app.get("/users/{user_id}")
def buscar_usuario(user_id: int):
    for user in users_db:
        if user["id"] == user_id:
            return user
    return {"erro": "Usuário não encontrado"}

@app.delete("/users/{user_id}")
def deletar_usuario(user_id: int):
    for user in users_db:
        if user["id"] == user_id:
            users_db.remove(user)
            return {"mensagem": "Usuário removido"}
    return {"erro": "Usuário não encontrado"}
