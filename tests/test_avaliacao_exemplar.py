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

"""
teste de instanciar uma objeto da classe avaliação de exemplar
"""
def test_instanciar_avaliacao_exemplar(av_exemplar: AvaliacaoExemplar):
    assert av_exemplar.id_avaliacao == 1
    assert av_exemplar.exemplar_id  == 1
    assert av_exemplar.nota         == 8
    assert av_exemplar.descricao    == "Teste de descrição"

"""
teste dos setters do atributo id_avaliacao (int)
"""
@pytest.mark.parametrize(
    "value",
    [
        None,
        10023,
        1,
        0
    ]
)
def test_setters_validos_id_avaliacao(av_exemplar: AvaliacaoExemplar, value: int | None):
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
def test_setters_invalidos_id_avaliacao(av_exemplar: AvaliacaoExemplar, value: int | float | bool):
    with pytest.raises((TypeError, ValueError)):
        av_exemplar.id_avaliacao = value
        av_exemplar.exemplar_id  = value


"""
teste dos setters do atributo id_exemplar (int)
"""
@pytest.mark.parametrize(
    "value",
    [
        None,
        10023,
        1,
        0
    ]
)
def test_setters_validos_exemplar_id(av_exemplar: AvaliacaoExemplar, value: int | None):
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
def test_setters_invalidos_exemplar_id(av_exemplar: AvaliacaoExemplar, value: int | float | bool):
    with pytest.raises((TypeError, ValueError)):
        av_exemplar.exemplar_id  = value

"""
Testes dos setters do atributo nota (float | int)
"""
@pytest.mark.parametrize(
    "value",
    [
        0,
        1,
        5.5,
        10,
    ]
)
def test_setters_validos_nota(av_exemplar: AvaliacaoExemplar, value: int | float):
    av_exemplar.nota = value

    assert av_exemplar.nota == value

@pytest.mark.parametrize(
    "value",
    [
        -1,
        -2.5,
        True,
        False,
        11,
        11.2
    ]
)
def test_setters_invalidos_nota(av_exemplar: AvaliacaoExemplar, value: int | float | bool):
    with pytest.raises((TypeError, ValueError)):
        av_exemplar.nota = value

"""
Testes dos setters do atributo descricao (str)
"""
@pytest.mark.parametrize(
    "value",
    [
        "Exemplo de descrição",
        "Desc",
        "   Outro exemplo de descrição   ",
    ]
)
def test_setters_validos_descricao(av_exemplar: AvaliacaoExemplar, value: str):
    av_exemplar.descricao = value

    assert av_exemplar.descricao == value.strip()

@pytest.mark.parametrize(
    "value",
    [
        12332,
        4534.43,
        True,
        False,
        "    ",
        "de",
        "Esse é um exemplo de descrição que deve ter mais de 200 caracteres para que o setter da classe AvaliacaoExemplar dê erro do tipo ValueError. Como ainda não deu 200 caracteres estou colando mais texto aleatório para completar."
    ]
)
def test_setters_invalidos_descricao(av_exemplar: AvaliacaoExemplar, value: int | float | bool | str):
    with pytest.raises((TypeError, ValueError)):
        av_exemplar.descricao = value