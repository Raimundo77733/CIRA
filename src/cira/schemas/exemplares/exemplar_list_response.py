from pydantic import BaseModel, Field
from .exemplar_schema import ExemplarSchema

class ExemplarListResponse(BaseModel):
    menssagem: str = Field(
        description="Mensagem sobre o resultado da operação",
        examples=["Lista de exemplares obtida!"]
    )

    exemplares: list[ExemplarSchema] = Field(
        description="Lista de exemplares cadastrados"
    )