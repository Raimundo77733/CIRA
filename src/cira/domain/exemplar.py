from .avaliacao_exemplar import AvaliacaoExemplar

""""
Essa classe representa um modelo de um livro no sistema, que é usado como base para os usuários adicionarem os seus livros para trocas.

OBS1: Verificar a possibilidade de criar um atributo de número de avaliações, pois pode ser útil para ser usado no calculo da nota do livro e nas funções __len__ e __index__

OBS2: Verificar a possibilidade de adicionar mais métodos especiais

OBS3: Deve ser verificado um método para criar os ids únicos durante o cadastro
"""

class Exemplar():
    def __init__(
        self,
        id:                 int,
        titulo:             str,
        subtitulo:          str,
        sinopse:            str,
        autor:              str,
        edicao:             int,
        ano_publicacao:     int,
        local_publicacao:   str,
        idioma:             str,
        avaliacoes:         list[AvaliacaoExemplar] | None, # lista com todas as avaliações do exemplar
    ):
        self.id:                int = id
        self.titulo:            str = titulo
        self.subtitulo:         str = subtitulo
        self.sinopse:           str = sinopse
        self.autor:             str = autor
        self.edicao:            int = edicao
        self.ano_publicacao:    int = ano_publicacao
        self.local_publicacao:  str = local_publicacao
        self.idioma:            str = idioma
        self.avaliacoes:        list[AvaliacaoExemplar] = avaliacoes
        self.nota_avaliacao:    float = calcular_nota_avaliacao()

    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self, valor):
        if not isinstance(valor, int):
            raise TypeError("O id deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("O id não pode ser negativo.")

        self._id = valor

    @property
    def titulo(self):
        return self._titulo
    
    @titulo.setter
    def titulo(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O título deve ser do tipo string.")
        
        tamanho = len(valor)
        if tamanho < 3 or tamanho > 100:
            raise ValueError("O título deve ter entre 3 e 100 letras")

        self._titulo = valor

    @property
    def subtitulo(self):
        return self._subtitulo
    
    @subtitulo.setter
    def subtitulo(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O subtítulo deve ser do tipo string.")
        
        tamanho = len(valor)
        if tamanho < 3 or tamanho > 100:
            raise ValueError("O subtítulo deve ter entre 3 e 100 letras")

        self._subtitulo = valor

    @property
    def sinopse(self):
        return self._sinopse
    
    @sinopse.setter
    def sinopse(self, valor):
        if not isinstance(valor, str):
            raise TypeError("A sinopse deve ser do tipo string.")
        
        tamanho = len(valor)
        if tamanho < 20 or tamanho > 300:
            raise ValueError("A sinopse deve ter entre 20 e 300 letras")

        self._sinopse = valor

    @property
    def autor(self):
        return self._autor
    
    @autor.setter
    def autor(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O nome do autor deve ser do tipo string.")
        
        tamanho = len(valor)
        if tamanho < 3 or tamanho > 50:
            raise ValueError("O nome do autor deve ter entre 3 e 50 letras")

        self._autor = valor

    @property
    def edicao(self):
        return self._edicao
    
    @edicao.setter
    def edicao(self, valor):
        if not isinstance(valor, int):
            raise TypeError("A edição deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("A edição não pode ser negativa.")

        self._edicao = valor

    @property
    def ano_publicacao(self):
        return self._ano_publicacao
    
    @ano_publicacao.setter
    def ano_publicacao(self, valor):
        if not isinstance(valor, int):
            raise TypeError("O ano de publicação deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("O ano de publicação não pode ser negativo.")

        self._ano_publicacao = valor

    @property
    def local_publicacao(self):
        return self._local_publicacao
    
    @local_publicacao.setter
    def local_publicacao(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O local de publicação deve ser do tipo string.")
        
        tamanho = len(valor)
        if tamanho < 3 or tamanho > 100:
            raise ValueError("O local de publicação deve ter entre 3 e 100 letras")

        self._local_publicacao = valor

    @property
    def idioma(self):
        return self._idioma
    
    @idioma.setter
    def idioma(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O idioma deve ser do tipo string.")
        
        tamanho = len(valor)
        if tamanho < 3 or tamanho > 100:
            raise ValueError("O idioma deve ter entre 3 e 100 letras")

        self._idioma = valor

    @property
    def nota_avaliacao(self):
        return self._nota_avaliacao
    
    @nota_avaliacao.setter
    def nota_avaliacao(self, valor):
        if not isinstance(valor, int):
            raise TypeError("A nota de avaliação deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("A nota de avaliação não pode ser negativa.")

        self._nota_avaliacao = valor

    """
    função que calcula a nota de avaliação de um exemplar iterando as suas avaliações e fazendo a média aritimética.
    Retorna zero se a lista de avaliações estiver vazia
    """
    def calcular_nota_avaliacao(self) -> int:
        nota = 0
        
        if self.avaliacoes is None:
            return nota
        
        numero_de_avaliacoes = len(self)
        for avaliacao in self.avaliacoes:
            nota += self.avaliacoes.nota

        nota = nota / numero_de_avaliacoes

        return nota

    @property
    def avaliacoes(self):
        return self._avaliacoes.copy()

    @avaliacoes.setter
    def avaliacoes(self, valor):
        if valor is None:
            self.avaliacoes = []
            return
        
        if not isinstance(valor, list):
            raise TypeError("As avaliações devem estar dentro de uma lista.")
        
        for avaliacao in valor:
            if not isinstance(avaliacao, AvaliacaoExemplar):
                raise TypeError("Todas as avaliações devem ser do tipo AvaliacaoExemplar.")

        self._avaliacoes = valor.copy()

    def adicionar_avaliacoes(self, avaliacao : AvaliacaoExemplar) -> None:
        lista_atual = self.avaliacoes
        lista_atual.append(avaliacao)
        self.avaliacoes = lista_atual

    def __repr__(self):
        return f"Exemplar(id = {self.id}, titulo = {self.titulo}, subtitulo = {self.subtitulo}, sinopse = {self.sinopse}, autor = {self.autor}, edicao = {self.edicao}, ano_publicacao = {self.ano_publicacao}, local_publicacao = {self.local_publicacao}, idioma = {self.idioma}, nota_avaliacao = {self.nota_avaliacao}, avaliacoes = {self.avaliacoes})"

    def __str__(self):
        lista_formatada = []
        
        if self._avaliacoes:    
            lista_formatada = "\n  - ".join(str(av) for av in self._avaliacoes)
        
        return f"""Exemplar
id                  = {self.id}
título              = {self.titulo} 
subtítulo           = {self.subtitulo}
sinopse             = {self.sinopse}
autor               = {self.autor} 
edição              = {self.edicao}
ano de publicação   = {self.ano_publicacao}
local de publicação = {self.local_publicacao}
idioma              = {self.idioma}
nota de avaliação   = {self.nota_avaliacao}
Avaliações          
{lista_formatada}"""

    """
    Retorna None caso o index ultrapasse o tamanho da lista de avaliações
    """
    def __index__(self, index):
        numero_de_avaliacoes = len(self)

        if index < numero_de_avaliacoes and index >= 0:
            return self.avaliacoes[index]
        else:
            return None

    def __len__(self) -> int:
        return len(self.avaliacoes)