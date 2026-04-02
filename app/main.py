from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas.cliente import Cliente
from app.models.queries import insertar_cliente, obtener_clientes

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/clientes")
def crear_cliente(cliente: Cliente):
    insertar_cliente(cliente.nombre, cliente.telefono, cliente.vehiculo)
    return {"mensaje": "Cliente agregado"}

@app.get("/clientes")
def listar_clientes():
    return obtener_clientes()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)