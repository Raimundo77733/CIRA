from fastapi import APIRouter, HTTPException

from cira.services import AveService
from cira.repository import AveRepoSQL
from cira.schemas.ave import (
    AveCreationResponse,
    AveCreationRequest
)

ave_router = APIRouter()

service = AveService(AveRepoSQL())

@ave_router.post(
    "/nova-avaliacao",
    response_model  = AveCreationResponse,
    summary         = "Cadastra uma nova avaliação de exemplar",
    description     = "Cadastra uma nova avaliação de exemplar no banco de dados",
    tags            = ["Exemplar"],
    responses       = {
        200: {
            "description": "Avaliação cadastrado com sucesso."
        },
        400: {
            "description": "Erro ao cadastrar avaliação."
        }
    },
    
)
async def nova_avaliacao(avaliacao: AveCreationRequest):
    try:
        print("a")
        
    except Exception as error:
        raise HTTPException(
            status_code = 400,
            detail      = f"Erro: {error}"
        )