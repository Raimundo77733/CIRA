from fastapi import FastAPI
from cira.routes import exemplar_router, ave_router

app = FastAPI(
    title="API do CIRA",
    description="API desenvolvida com FastAPI",
    version="1.0.0"
)

app.include_router(exemplar_router, prefix="/exemplar", tags=["Exemplar"])
app.include_router(ave_router, prefix="/ave", tags=["Avaliacao_Exemplar"])