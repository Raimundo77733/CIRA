from fastapi import APIRouter, HTTPException

from cira.services import ExemplarService
from cira.repository import ExemplarRepoSQL
from cira.schemas.exemplares import (
    ExemplarSchema, 
    ExemplarListResponse, 
    ExemplarCreationResponse, 
    ExemplarCreationRequest
)

exemplar_router = APIRouter()
service = ExemplarService(ExemplarRepoSQL())

@exemplar_router.post(
    "/novo-exemplar",
    response_model  = ExemplarCreationResponse,
    summary         = "Cadastra um novo exemplar",
    description     = "Cadastra um novo exemplar no banco de dados",
    tags            = ["Avaliacao_Exemplar"],
    responses       = {
        200: {
            "description": "Exemplar cadastrado com sucesso."
        },
        400: {
            "description": "Erro ao cadastrar exemplar."
        }
    },
    
)
async def novo_exemplar(exemplar: ExemplarCreationRequest):
    try:
        return service.salvar(exemplar.model_dump())
                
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
    tags            = ["Exemplar"],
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