from .exemplar import Exemplar

""""
OBS1: Deve ser verificado um método para criar os ids únicos durante o cadastro

OBS2: Verificar a possibilidade de criar um atributo de número de exemplares na lista de desejo, pois pode ser útil para ser usado no calculo da nota do livro e nas funções __len__ e __index__
"""

class ListaDesejo:
    """Representa a lista de desejo de um usuário.
    
    Attributes:
        id_lista (int): identificador da lista de desejo no banco de dados.
        usuario_id (int): identificador do usuário dono da lista de desejo.
        exemplares_desejados (list[Exemplar]): lista de exemplares desejados.
    """

    def __init__(
        self,
        id_lista:               int | None,
        usuario_id:             int,
        exemplares_desejados:   list[Exemplar] # Lista com os ids dos exemplares desejados
    ):
        self.id_lista:              int = id_lista
        self.usuario_id:            int = usuario_id
        self.exemplares_desejados:  list[Exemplar] = exemplares_desejados

    @property
    def id_lista(self) -> int | None:
        return self._id_lista
    
    @id_lista.setter
    def id_lista(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            if valor == None:
                pass
            else:
                raise TypeError("O id da lista de desejo deve ser do tipo inteiro (este apenas durante a inicialização de um novo objeto).")
        elif valor < 0:
            raise ValueError("O id da lista de desejo não pode ser negativo.")

        self._id_lista = valor

    @property
    def usuario_id(self) -> int:
        return self._usuario_id
    
    @usuario_id.setter
    def usuario_id(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("O id do usuario dono da lista de desejo deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("O id do usuario dono da lista de desejo não pode ser negativo.")

        self._usuario_id = valor

    @property
    def exemplares_desejados(self) -> tuple[Exemplar, ...]:
        return tuple(self._exemplares_desejados)

    @exemplares_desejados.setter
    def exemplares_desejados(self, valor):
        if not isinstance(valor, list):
            raise TypeError("Os exemplares desejados devem estar dentro de uma lista.")
        
        for livro in valor:
            if not isinstance(livro, Exemplar):
                raise TypeError("Todas os exemplares devem ser da classe Exemplar.")

        self._exemplares_desejados = valor.copy()

    def __repr__(self) -> str:
        return f"ListaDesejo(id_lista = {self.id_lista}, usuario_id = {self.usuario_id}, exemplares_desejados = {self.exemplares_desejados})"

    def __str__(self) -> str:
        lista_formatada = "\n  - ".join(str(av) for av in self.exemplares_desejados)
        
        return f"""Lista de Desejos
(id da lista de desejo  = {self.id_lista}, 
id do usuário           = {self.usuario_id}, 
Livros Desejados
{lista_formatada}"""

    def __len__(self) -> int:
        return len(self._exemplares_desejados)
