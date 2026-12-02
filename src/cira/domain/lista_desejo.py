from .exemplar import Exemplar

""""
Essa classe é uma Lista de desejo, na qual o usuário consegue selecionar um exemplar no sistema para ser notificado caso a quantidade de livros cadastradas no sistema seja >= 0 e que esteja disponível para troca.

OBS1: Deve ser verificado um método para criar os ids únicos durante o cadastro

OBS2: Verificar a possibilidade de criar um atributo de número de livros na lista de desejo, pois pode ser útil para ser usado no calculo da nota do livro e nas funções __len__ e __index__
"""

class ListaDesejo():
    def __init__(
        self,
        id_lista:           int,
        usuario_id:         int,
        livros_desejados:   list[Exemplar] | None # Lista com os ids dos livros desejados
    ):
        self.id_lista:          int = id_lista
        self.usuario_id:        int = usuario_id
        self.livros_desejados:  list[int] = livros_desejados

    @property
    def id_lista(self):
        return self._id_lista
    
    @id_lista.setter
    def id_lista(self, valor):
        if not isinstance(valor, int):
            raise TypeError("O id da lista de desejo deve ser do tipo inteiro.")
        if valor < 0:
            raise valueError("O id da lista de desejo não pode ser negativo.")

        self._id_lista = valor

    @property
    def usuario_id(self):
        return self._usuario_id
    
    @usuario_id.setter
    def usuario_id(self, valor):
        if not isinstance(valor, int):
            raise TypeError("O id do usuario dono da lista de desejo deve ser do tipo inteiro.")
        if valor < 0:
            raise valueError("O id do usuario dono da lista de desejo não pode ser negativo.")

        self._usuario_id = valor

    @property
    def livros_desejados(self):
        return self._livros_desejados.copy()

    @livros_desejados.setter
    def livros_desejados(self, valor):
        if valor is None:
            self.livros_desejados = []
            return
        
        if not isinstance(valor, list):
            raise TypeError("Os exemplares desejados devem estar dentro de uma lista.")
        
        for livro in valor:
            if not isinstance(livro, Exemplar):
                raise TypeError("Todas os exemplares devem ser da classe Exemplar.")

        self._livros_desejados = valor.copy()

    def adicionar_livros_desejados(self, livro : Exemplar) -> None:
        lista_atual = self.livros_desejados
        lista_atual.append(livro)
        self.livros_desejados = lista_atual

    def __repr__(self):
        return f"ListaDesejo(id_lista = {self.id_lista}, usuario_id = {self.usuario_id}, livros_desejados = {self.livros_desejados})"

    def __str__(self):
        lista_formatada = []
        
        if self._livros_desejados:    
            lista_formatada = "\n  - ".join(str(av) for av in self._livros_desejados)
        
        return f"""Lista de Desejos
(id da lista de desejo  = {self.id_lista}, 
id do usuário           = {self.usuario_id}, 
Livros Desejados
{self.lista_formatada}"""

    """
    Retorna None caso o index ultrapasse o tamanho da lista de desejos
    """
    def __index__(self, index):
        numero_de_livros = len(self)

        if index < numero_de_livros and index >= 0:
            return self.numero_de_livros[index]
        else:
            return None

    def __len__(self) -> int:
        return len(self.livros_desejados)
