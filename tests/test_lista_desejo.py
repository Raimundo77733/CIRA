from collections.abc import Callable

import pytest

from cira import Exemplar, ListaDesejo


def test_instanciar_lista_de_desejo(lista_de_desejo: ListaDesejo):
    assert lista_de_desejo.id_lista         == 0
    assert lista_de_desejo.usuario_id       == 1
    assert lista_de_desejo.exemplares_desejados == ()

@pytest.mark.parametrize(
    "value",
    [
        0,
        1,
        55,
        None
    ]
)
def test_setters_validos_id_lista(lista_de_desejo: ListaDesejo, value):
    lista_de_desejo.id_lista = value

    assert lista_de_desejo.id_lista == value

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
def test_setters_invalidos_id_lista(lista_de_desejo: ListaDesejo, value):
    with pytest.raises((TypeError, ValueError)):
        lista_de_desejo.id_lista = value

@pytest.mark.parametrize(
    "value",
    [
        0,
        1,
        55,
    ]
)
def test_setters_validos_usuario_id(lista_de_desejo: ListaDesejo, value):
    lista_de_desejo.usuario_id = value

    assert lista_de_desejo.usuario_id == value

@pytest.mark.parametrize(
    "value",
    [
        -1,
        -141,
        True,
        False,
        "teste de str",
        None
    ]
)
def test_setters_invalidos_usuario_id(lista_de_desejo: ListaDesejo, value):
    with pytest.raises((TypeError, ValueError)):
        lista_de_desejo.usuario_id = value

@pytest.mark.parametrize(
    "quantidade",
    [
        1,
        2,
        3
    ]
)
def test_setters_validos_exemplares_desejados(
        lista_de_desejo:    ListaDesejo, 
        exemplar_factory:   Callable[[int, str], Exemplar],
        quantidade:         int
    ):
        value = [
            exemplar_factory(i, f"Exemplar número {i}") for i in range(quantidade)
        ]
        
        lista_de_desejo.exemplares_desejados = value

        assert lista_de_desejo.exemplares_desejados == tuple(value)

@pytest.mark.parametrize(
    "value",
    [
        None,
        False,
        True,
        1,
        2.3,
        "teste de texto",
        [1],
        ["2"],
        [True, 1],
    ]
)
def test_setters_invalidos_exemplares_desejados(lista_de_desejo: ListaDesejo, value):
    with pytest.raises(TypeError):
        lista_de_desejo.exemplares_desejados = value

def test_setter_rejeita_exemplar_fora_de_lista(
    lista_de_desejo:    ListaDesejo,
    exemplar_factory:   Callable[[int, str], Exemplar],
):
    exemplar = exemplar_factory(1, "Exemplar número 1")
    
    with pytest.raises(TypeError):
        lista_de_desejo.exemplares_desejados = exemplar

def test_setter_rejeita_lista_com_item_invalido(
    lista_de_desejo:    ListaDesejo,
    exemplar_factory:   Callable[[int, str], Exemplar],
):
    with pytest.raises(TypeError):
        lista_de_desejo.exemplares_desejados = [exemplar_factory(1, "Exemplar número 1"), 1]