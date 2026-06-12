import asyncio
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from scrapers.pacheco import buscar_pacheco
from scrapers.pague_menos import buscar_pague_menos
from scrapers.venancio import buscar_venancio

app = FastAPI(title="Compara Farmácias RJ")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/buscar")
async def buscar(medicamento: str = Query(..., min_length=2)):
    resultados = await asyncio.gather(
        buscar_pacheco(medicamento),
        buscar_pague_menos(medicamento),
        buscar_venancio(medicamento),
    )
    return [r for r in resultados if r is not None]
