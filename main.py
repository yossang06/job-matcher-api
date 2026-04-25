from fastapi import FastAPI
from pydantic import BaseModel
from model import calculate_match
from database import iniciar_bd, guardar_resultado

app = FastAPI()

iniciar_bd()

class SolicitudComparacion(BaseModel):
    cv: str
    vacante: str

@app.get("/")
def inicio():
    return {"mensaje": "API de compatibilidad funcionando "}

@app.post("/comparar")
def comparar(solicitud: SolicitudComparacion):
    puntaje = calculate_match(solicitud.cv, solicitud.vacante)
    guardar_resultado(puntaje)

    return {
        "porcentaje_compatibilidad": f"{puntaje}%",
        "nivel": "Alto" if puntaje > 70 else "Medio" if puntaje > 40 else "Bajo"
    }