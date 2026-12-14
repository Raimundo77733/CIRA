from fastapi import APIRouter, HTTPException

from cira.repository import ExemplarRepoSQL
from cira.services import ExemplarService

exemplar_router = APIRouter()

service = ExemplarService(ExemplarRepoSQL())

@exemplar_router.post("/novo-exemplar")
async def novo_exemplar(data: dict):
    try:
        return service.salvar(data)
                
    except Exception as error:
        raise HTTPException(
            status_code = 400,
            detail      = f"Erro: {error}"
        )

@exemplar_router.get("/listar-exemplares")
async def listar_exemplares():
    try:
        return service.listar()
    
    except Exception as error:
        raise HTTPException(
            status_code = 400,
            detail      = f"{error}"
        )