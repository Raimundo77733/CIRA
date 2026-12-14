from collections.abc import Callable

import pytest

from cira import AvaliacaoExemplar, Exemplar, ListaDesejo


@pytest.fixture
def exemplar_factory() -> Callable[[int, str], Exemplar]:
    def criar(id: int, titulo: str):    
        return Exemplar(
            id                 = id,
            titulo             = titulo,
            subtitulo          = "Teste de subtítulo",
            sinopse            = "Teste de sinopse com pelo menos 20 caracteres",
            autor              = "Joãozinho",
            edicao             = 1,
            ano_publicacao     = 1995,
            local_publicacao   = "Brasil",
            idioma             = "Português",
            avaliacoes         = [],
        )
    
    return criar

@pytest.fixture
def lista_de_desejo() -> ListaDesejo:
    return ListaDesejo(
        id_lista                = 0,  
        usuario_id              = 1,
        exemplares_desejados    = []
    )

@pytest.fixture
def av_exemplar() -> AvaliacaoExemplar:
    return AvaliacaoExemplar(
        id_avaliacao    = 1,
        exemplar_id     = 1,
        nota            = 8, 
        descricao       = "Teste de descrição"
    )
