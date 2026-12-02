from fastapi import FastAPI
from produto.rotas import router as produtos_router

app = FastAPI(title="Controle de Estoque API")


@app.get("/saude")
def saude():
    return {"status": "ok"}


app.include_router(produtos_router)
