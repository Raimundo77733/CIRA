from pydantic import BaseModel, Field

class ExemplarCreationRequest(BaseModel):
    id: None = Field(
        description="Identificador deve ser nulo durante a requisição",
        examples=[None]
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

    avaliacoes: None = Field(
        description="Avaliações do exemplar",
        examples=[None]
    ) 