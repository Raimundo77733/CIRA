#Falta importar classes administrador,endereco e troca para funcionar
'''PontoTroca representa um ponto onde ocorrem as trocas com endereço e administrador resposável
'''
from .administrador import Administrador
from .endereco import Endereco
from .troca import Troca


class PontoTroca:
    def __init__(
        self,
        id_ponto:       int,
        cod:            str,
        administrador:  Administrador,
        endereco:       Endereco,
    ) -> None:
        self.id_ponto:  int = id_ponto
        self.cod:       str = cod
        self.administrador = administrador  
        self.endereco = endereco            
        self._trocas:   list[Troca] = []

    def __len__(self) -> int:
        '''Retorna o número de trocas do ponto'''
        return len(self._trocas)

    def adicionar_troca(self, troca: Troca) -> None:
        '''Armazena uma troca no histório do ponto'''
        if not isinstance(troca, Troca):
            raise TypeError("A variável informada não é instância de Troca")
        self._trocas.append(troca)

    @property
    def trocas(self) -> list[Troca]:
        return self._trocas.copy()

    @property
    def administrador(self) -> Administrador:
        return self._administrador

    @administrador.setter
    def administrador(self, administrador: Administrador) -> None:
        if not isinstance(administrador, Administrador):
            raise TypeError("A variável informada não é instância de Administrador")
        self._administrador = administrador

    @property
    def endereco(self) -> Endereco:
        return self._endereco

    @endereco.setter
    def endereco(self, end: Endereco) -> None:
        if not isinstance(end, Endereco):
            raise TypeError("A variável informada não é instância de Endereco")
        self._endereco = end