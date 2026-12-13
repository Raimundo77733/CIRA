from fastapi import APIRouter

from cira import Exemplar

router = APIRouter()

lista_exemplares = []

@router.post("/novo-exemplar")
async def novo_exemplar(data: dict):
    try:
        exemplar = Exemplar.from_dict(data)

        lista_exemplares.append(exemplar)

        return {
            "messagem": "Exemplar cadastrado!",
            "exemplar cadastrado": exemplar.to_dict()
        }
        
    except Exception as error:
        raise HTTPException(
            status_code = 400,
            detail      = f"{error}"
        )

@router.get("/listar-exemplares")
async def listar_exemplares():
    try:
        exemplares = {
            exemplar.to_dict() 
            for exemplar in lista_exemplares
        }

        return {
            "messagem": "Lista de exemplares obtida!",
            "exemplares": exemplares
        }

    except Exception as error:
        raise HTTPException(
            status_code = 400,
            detail      = f"{error}"
        )