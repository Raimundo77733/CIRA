from fastapi import APIRouter, HTTPException

from cira.services import ExemplarService
from cira.repository import ExemplarRepoSQL
from cira.schemas import ExemplarSchema, ExemplarListResponse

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

@exemplar_router.get(
    "/listar-exemplares",
    response_model  = ExemplarListResponse,
    summary         = "Listar Exemplares cadastrados",
    description     = "Lista os exemplares cadastrados no banco de dados",
    tags            = ["Exemplares"],
    responses       = {
        200: {
            "description": "Exemplares listados com sucesso."
        },
        400: {
            "description": "Erro ao listar exemplares."
        }
    },
)
async def listar_exemplares():
    try:
        return service.listar()
    
    except Exception as error:
        raise HTTPException(
            status_code = 400,
            detail      = f"{error}"
        )