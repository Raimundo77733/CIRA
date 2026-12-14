from pydantic import BaseModel, Field
from .exemplar_schema import ExemplarSchema

class ExemplarCreationResponse(BaseModel):
    menssagem: str = Field(
        description="Mensagem sobre o resultado da operação",
        examples=["Exemplar cadastrado com sucesso!"]
    )

    exemplar_cadastrado: ExemplarSchema = Field(
        description="Exemplar cadastrado"
    )