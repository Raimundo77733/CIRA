from fastapi import FastAPI, HTTPException
from .routes import exemplar_route

app = FastAPI(
    title="API do CIRA",
    description="API desenvolvida com FastAPI",
    version="1.0.0"
)

app.include_router(exemplar_route.router, prefix="/exemplar", tags=["Exemplar"])