""""
Essa classe é uma avaliação de um exemplar no sistema, possuindo o id de um exemplar para fazer a ligação.

OBS1: Deve ser verificado um método para criar os ids únicos durante o cadastro

OBS2: Ao cadastrar uma avaliação o exemplar deve ser notificado de alguma forma para ter ela adiciona a sua lista interna

OBS3: Verificar a possibilidade de existir apenas uma classe de Avaliação no sistema, mas ela teria um campo para identificação do seu tipo. Também poderia existir uma classe pai chamada Avaliação das quais as outras herdassem os pontos em comum.
"""

class AvaliacaoExemplar():
    def __init__(
        self,
        exemplar_id:    int,
        id_avaliacao:   int,
        nota:           float,
        descricao:      str,
    ):
        self.id_avaliacao:  int = id_avaliacao
        self.exemplar_id:   int = exemplar_id
        self.nota:          float = nota
        self.descricao:     str = descricao

    @property
    def id_avaliacao(self):
        return self._id_avaliacao
    
    @id_avaliacao.setter
    def id_avaliacao(self, valor):
        if not isinstance(valor, int):
            raise TypeError("O id da avaliação do exemplar deve ser do tipo inteiro.")
        if valor < 0:
            raise valueError("O id da avaliação do exemplar não pode ser negativo.")

        self._id_avaliacao = valor

    @property
    def exemplar_id(self):
        return self._exemplar_id
    
    @exemplar_id.setter
    def exemplar_id(self, valor):
        if not isinstance(valor, int):
            raise TypeError("O id do exemplar avaliado deve ser do tipo inteiro.")
        if valor < 0:
            raise valueError("O id do exemplar avaliado não pode ser negativo.")

        self._exemplar_id = valor

    @property
    def nota(self):
        return self._nota
    
    @nota.setter
    def nota(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError("A nota de uma avaliação de um exemplar deve ser do tipo inteiro ou float.")
        if valor < 0 or valor > 10:
            raise valueError("A nota de uma avaliação de um exemplar deve estar entre 0 e 10.")

        self._nota = valor
    
    @property
    def descricao(self):
        return self._descricao
    
    @descricao.setter
    def descricao(self, valor):
        if not isinstance(valor, str):
            raise TypeError("A descrição da avaliação de um exemplar deve ser do tipo string.")
        
        tamanho = len(valor)
        if tamanho < 3 or tamanho > 200:
            raise valueError("A descrição da avaliação de um exemplar deve ter entre 3 e 200 letras")

        self._descricao = valor


    def __repr__(self):
        return f"AvaliacaoExemplar(id_avaliacao = {self.id_avaliacao}, nota = {self.nota}, descricao = {self.descricao}, exemplar_id = {self.exemplar_id})"

    def __str__(self):
        return f"""Avaliação do Exemplar
id da avaliação = {self.id_avaliacao}
nota            = {self.nota}
descrição       = {self.descricao}
id do exemplar  = {self.exemplar_id})"""
