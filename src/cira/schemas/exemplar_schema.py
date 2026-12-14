from pydantic import BaseModel, Field

class ExemplarSchema(BaseModel):
    id: int = Field(
        description="Identificador único do exemplar",
        examples=[1]
    )

    titulo: str = Field(
        description="Título principal do exemplar",
        examples=["Dom Casmurro"]
    )

    subtitulo: str = Field(
        description="Subtítulo do exemplar",
        examples=["Edição comemorativa"]
    )

    sinopse: str = Field(
        description="Resumo ou descrição do conteúdo do exemplar",
        examples=["Romance que narra a história de Bentinho e Capitu."]
    )

    autor: str = Field(
        description="Nome do autor responsável pela obra",
        examples=["Machado de Assis"]
    )

    edicao: int = Field(
        description="Número da edição da obra",
        examples=[2]
    )

    ano_publicacao: int = Field(
        description="Ano em que a obra foi publicada",
        examples=[1899]
    )

    local_publicacao: str = Field(
        description="Cidade ou local onde a obra foi publicada",
        examples=["Rio de Janeiro"]
    )

    idioma: str = Field(
        description="Idioma em que a obra foi publicada",
        examples=["Português"]
    )

    avaliacoes: list = Field(
        description="Avaliações do exemplar",
        examples=[[]],
        default_factory=list
    )

    nota_avaliacao: float = Field(
        description="Nota média de avaliação do exemplar",
        examples=[0]
    )