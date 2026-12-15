from pydantic import BaseModel, Field
from .avaliacao_exemplar_schema import AvalicaoExemplarSchema

class AveCreationResponse(BaseModel):
    menssagem: str = Field(
        description="Mensagem sobre o resultado da operação",
        examples=["Avaliação de exemplar cadastrada com sucesso!"]
    )

    avaliação_de_exemplar_cadastrada: AvalicaoExemplarSchema = Field(
        description="Avaliação de exemplar cadastrada"
    )