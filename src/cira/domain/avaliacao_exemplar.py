"""
OBS1: Deve ser verificado um método para criar os ids únicos durante o cadastro

OBS2: Ao cadastrar uma avaliação o exemplar deve ser notificado de alguma forma para ter ela adiciona a sua lista interna

OBS3: Verificar a possibilidade de existir apenas uma classe de Avaliação no sistema, mas ela teria um campo para identificação do seu tipo. Também poderia existir uma classe pai chamada Avaliação das quais as outras herdassem os pontos em comum.

OBS4: Talvez seja bom mudar ela para um dataclass.
"""

class AvaliacaoExemplar:
    """Representa uma avaliação de um exemplar no sistema.

    Attributes:
        id_avaliação (int | None): id da avaliação no banco de dados. 
        exemplar_id (int): id do exemplar avaliado.
        nota (float): nota dada pelo usuário para o exemplar.
        descricao (str): descrição da avaliação do exemplar.
    """

    def __init__(
        self,
        id_avaliacao:   int | None,
        exemplar_id:    int,
        nota:           float,
        descricao:      str,
    ):
        self.id_avaliacao:  int = id_avaliacao
        self.exemplar_id:   int = exemplar_id
        self.nota:          float = nota
        self.descricao:     str = descricao

    def to_dict(self) -> dict:
        return {
            self.id_avaliacao : {
                "exemplar_id"   : self.exemplar_id,
                "nota"          : self.nota,
                "descricao"     : self.descricao
            },
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> AvaliacaoExemplar:
        return cls(
            **data
        )

    @property
    def id_avaliacao(self) -> int:
        return self._id_avaliacao
    
    @id_avaliacao.setter
    def id_avaliacao(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            if valor == None:
                pass
            else:
                raise TypeError("O id da avaliação do exemplar deve ser do tipo inteiro ou none (este apenas durante a inicialização de um novo objeto).")
        elif valor < 0:
            raise ValueError("O id da avaliação do exemplar não pode ser negativo.")

        self._id_avaliacao = valor

    @property
    def exemplar_id(self) -> int:
        return self._exemplar_id
    
    @exemplar_id.setter
    def exemplar_id(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("O id do exemplar deve ser do tipo inteiro.")
        elif valor < 0:
            raise ValueError("O id do exemplar avaliado não pode ser negativo.")

        self._exemplar_id = valor

    @property
    def nota(self) -> float:
        return self._nota
    
    @nota.setter
    def nota(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("A nota de uma avaliação de um exemplar deve ser do tipo inteiro ou float.")
        if valor < 0 or valor > 10:
            raise ValueError("A nota de uma avaliação de um exemplar deve estar entre 0 e 10.")

        self._nota = valor
    
    @property
    def descricao(self) -> str:
        return self._descricao
    
    @descricao.setter
    def descricao(self, valor):
        if not isinstance(valor, str):
            raise TypeError("A descrição da avaliação de um exemplar deve ser do tipo string.")
        
        valor = valor.strip()
        tamanho_str = len(valor)

        if tamanho_str < 3 or tamanho_str > 200:
            raise ValueError("A descrição da avaliação de um exemplar deve ter entre 3 e 200 letras")

        self._descricao = valor

    def __repr__(self) -> str:
        return f"AvaliacaoExemplar(id_avaliacao = {self.id_avaliacao}, nota = {self.nota}, descricao = {self.descricao}, exemplar_id = {self.exemplar_id})"

    def __str__(self) -> str:
        return f"""Avaliação do Exemplar
id da avaliação = {self.id_avaliacao}
nota            = {self.nota}
descrição       = {self.descricao}
id do exemplar  = {self.exemplar_id})"""
