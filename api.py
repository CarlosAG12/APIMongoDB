from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient

app = FastAPI()

cliente = MongoClient("mongodb+srv://admin:xWA1o5ruCfAGEiUz@transcripcion.pwfccmu.mongodb.net/?appName=Transcripcion")

db = cliente["NOVA"]

usuarios = db["Usuarios"]

class Usuario(BaseModel):
    usuario  : str
    password : str

@app.post("/login")
def login(datos: Usuario):

    usuarios.insert_one({
        "usuario" : datos.usuario,
        "password" : datos.password
    })

    return{
        "estado" : "ok"
    }