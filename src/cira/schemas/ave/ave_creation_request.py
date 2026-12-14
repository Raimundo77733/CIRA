from pydantic import BaseModel, Field

class AveCreationRequest(BaseModel):
    id_avaliacao: None = Field(
        description="Identificador único da avaliação do exemplar",
        examples=[None]
    )

    exemplar_id: int  = Field(
        description="Identificador do exemplar avaliado",
        examples=[3]
    )

    nota: float = Field(
        description = "Nota da avaliação do exemplar",
        example     = 10
    )

    descricao: str = Field(
        description = "Descrição da avaliação do exemplar",
        example     = "Livro muito bom, um dos melhores do gênero de ficção!"
    )