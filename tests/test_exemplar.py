from collections.abc import Callable

import pytest

from cira import Exemplar


@pytest.fixture
def exemplar(exemplar_factory: Callable[[int, str], Exemplar]) -> Exemplar:
    return exemplar_factory(1, "Teste de título")

def test_instanciar_exemplar(exemplar: Exemplar):
    assert exemplar.id                 == 1
    assert exemplar.titulo             == "Teste de título"
    assert exemplar.subtitulo          == "Teste de subtítulo"
    assert exemplar.sinopse            == "Teste de sinopse com pelo menos 20 caracteres"
    assert exemplar.autor              == "Joãozinho"
    assert exemplar.edicao             == 1
    assert exemplar.ano_publicacao     == 1995
    assert exemplar.local_publicacao   == "Brasil"
    assert exemplar.idioma             == "Português"
    assert exemplar.avaliacoes         == ()

@pytest.mark.parametrize(
    "value",
    [
        0,
        1,
        55,
        None
    ]
)
def test_setters_validos_id(exemplar: Exemplar, value):
        exemplar.id = value

        assert exemplar.id == value

@pytest.mark.parametrize(
    "value",
    [
        -1,
        -141,
        True,
        False,
        "teste de str"
    ]
)
def test_setters_invalidos_id(exemplar: Exemplar, value):
    with pytest.raises((TypeError, ValueError)):
        exemplar.id = value

@pytest.mark.parametrize(
    "value",
    [
        "Titulo 1",
        " Titulo 1 ",
        "Pai",
    ]
)
def test_setters_validos_titulo(exemplar: Exemplar, value):
    exemplar.titulo = value

    assert exemplar.titulo == value.strip()

@pytest.mark.parametrize(
    "value",
    [
        12332,
        4534.43,
        True,
        False,
        "    ",
        "de",
        "Esse é um exemplo de titulo que deve ter mais de 200 caracteres para que o setter da classe AvaliacaoExemplar dê erro do tipo ValueError. Como ainda não deu 200 caracteres estou colando mais texto aleatório para completar."
    ]
)
def test_setters_invalidos_titulo(exemplar: Exemplar, value):
    with pytest.raises((TypeError, ValueError)):
        exemplar.titulo = value

@pytest.mark.parametrize(
    "value",
    [
        "Subttulo 1",
        " Subtitulo 1 ",
        "sub",
    ]
)
def test_setters_validos_subtitulo(exemplar: Exemplar, value):
    exemplar.subtitulo = value

    assert exemplar.subtitulo == value.strip()

@pytest.mark.parametrize(
    "value",
    [
        12332,
        4534.43,
        True,
        False,
        "    ",
        "de",
        "Esse é um exemplo de subtitulo que deve ter mais de 200 caracteres para que o setter da classe AvaliacaoExemplar dê erro do tipo ValueError. Como ainda não deu 200 caracteres estou colando mais texto aleatório para completar."
    ]
)
def test_setters_invalidos_subtitulo(exemplar: Exemplar, value):
    with pytest.raises((TypeError, ValueError)):
        exemplar.subtitulo = value