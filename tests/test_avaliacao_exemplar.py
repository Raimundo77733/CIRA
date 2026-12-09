import pytest

from cira import AvaliacaoExemplar

@pytest.fixture
def av_exemplar() -> AvaliacaoExemplar:
    return AvaliacaoExemplar(
        id_avaliacao    = 1,
        exemplar_id     = 1,
        nota            = 8, 
        descricao       = "Teste de descrição"
    )

def test_instanciar_avaliacao_exemplar(av_exemplar : AvaliacaoExemplar):
    assert av_exemplar.id_avaliacao == 1
    assert av_exemplar.exemplar_id  == 1
    assert av_exemplar.nota         == 8
    assert av_exemplar.descricao    == "Teste de descrição"

# Setter tests
# id_avaliacao
@pytest.mark.parametrize(
    "value",
    [
        None,
        10023,
        1,
        0
    ]
)
def test_setters_validos_id_avaliacao_e_exemplar_id(av_exemplar: AvaliacaoExemplar, value: int | None) -> None:
    av_exemplar.id_avaliacao = value
    av_exemplar.exemplar_id  = value
    
    assert av_exemplar.id_avaliacao == value
    assert av_exemplar.exemplar_id  == value

@pytest.mark.parametrize(
    "value",
    [
        323.42,
        -12,
        -1,
        True,
        False
    ]
)
def test_setters_invalidos_id_avaliacao_e_exemplar_id(av_exemplar: AvaliacaoExemplar, value: int | float | bool) -> None:
    with pytest.raises((TypeError, ValueError)):
        av_exemplar.id_avaliacao = value
        av_exemplar.exemplar_id  = value

# id_exemplar
@pytest.mark.parametrize(
    "value",
    [
        None,
        10023,
        1,
        0
    ]
)
def test_setters_validos_exemplar_id(av_exemplar: AvaliacaoExemplar, value: int | None) -> None:
    av_exemplar.exemplar_id  = value
    
    assert av_exemplar.exemplar_id  == value

@pytest.mark.parametrize(
    "value",
    [
        323.42,
        -12,
        -1,
        True,
        False
    ]
)
def test_setters_invalidos_exemplar_id(av_exemplar: AvaliacaoExemplar, value: int | float | bool) -> None:
    with pytest.raises((TypeError, ValueError)):
        av_exemplar.exemplar_id  = value