from .avaliacao_exemplar import AvaliacaoExemplar

"""
OBS1: Verificar a possibilidade de criar um atributo de número de avaliações, pois pode ser útil para ser usado no calculo da nota do livro e nas funções __len__ e __index__

OBS2: Verificar a possibilidade de adicionar mais métodos especiais

OBS3: Deve ser verificado um método para criar os ids únicos durante o cadastro
"""

class Exemplar:
    """"Representa um modelo de um livro no sistema.
    
    Attributes:
        id (int): identicador do exemplar no banco de dados.
        titulo (str): titulo do exemplar.
        subtitulo (str): subtitulo do exemplar.
        sinopse (str): resumo do exemplar.
        autor (str): nome(s) do(s) escritor(es) do exemplar.
        edicao (int): número da edição do exemplar.
        ano_publicacao (int): ano de lançamento do exemplar.
        local_publicacao (str): local onde esse exemplar foi lançado.
        idioma (str): lingua do exemplar em questão.
        avaliacoes (list[AvaliacaoExemplar]): lista com todas as avaliações desse exemplar.
    """
    
    def __init__(
        self,
        id:                 int | None,
        titulo:             str,
        subtitulo:          str,
        sinopse:            str,
        autor:              str,
        edicao:             int,
        ano_publicacao:     int,
        local_publicacao:   str,
        idioma:             str,
        avaliacoes:         list[AvaliacaoExemplar], # lista com todas as avaliações do exemplar
    ):
        self.id:                int | None = id
        self.titulo:            str = titulo
        self.subtitulo:         str = subtitulo
        self.sinopse:           str = sinopse
        self.autor:             str = autor
        self.edicao:            int = edicao
        self.ano_publicacao:    int = ano_publicacao
        self.local_publicacao:  str = local_publicacao
        self.idioma:            str = idioma
        self.avaliacoes:        list[AvaliacaoExemplar] = avaliacoes
        self.nota_avaliacao:    float = self._calcular_nota_avaliacao()

    def to_dict(self) -> dict:
        return {
            self.id : {
                "titulo"            : self.titulo,
                "subtitulo"         : self.subtitulo,
                "sinopse"           : self.sinopse,
                "autor"             : self.autor,
                "edicao"            : self.edicao,
                "ano_publicacao"    : self.ano_publicacao,
                "local_publicacao"  : self.local_publicacao,
                "idioma"            : self.idioma,
                "avaliacoes"        : self.avaliacoes,
                "nota_avaliacao"    : self.nota_avaliacao
            },
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> Exemplar:
        id, atributos = next(iter(data.items()))
        
        return cls(
            id = id,
            **atributos
        )

    @property
    def id(self) -> int | None:
        return self._id
    
    @id.setter
    def id(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            if isinstance(valor, str):
                valor = int(valor)
            elif valor == None:
                pass
            else:
                raise TypeError("O id deve ser do tipo inteiro ou none (este apenas durante a inicialização de um novo objeto).")
        elif valor < 0:
            raise ValueError("O id não pode ser negativo.")

        self._id = valor

    @property
    def titulo(self) -> str:
        return self._titulo
    
    @titulo.setter
    def titulo(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O título deve ser do tipo string.")
        
        valor = valor.strip()
        tamanho = len(valor)

        if tamanho < 3 or tamanho > 100:
            raise ValueError("O título deve ter entre 3 e 100 letras")

        self._titulo = valor

    @property
    def subtitulo(self) -> str:
        return self._subtitulo
    
    @subtitulo.setter
    def subtitulo(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O subtítulo deve ser do tipo string.")
        
        valor = valor.strip()
        tamanho = len(valor)

        if tamanho < 3 or tamanho > 100:
            raise ValueError("O subtítulo deve ter entre 3 e 100 letras")

        self._subtitulo = valor

    @property
    def sinopse(self) -> str:
        return self._sinopse
    
    @sinopse.setter
    def sinopse(self, valor):
        if not isinstance(valor, str):
            raise TypeError("A sinopse deve ser do tipo string.")
        
        valor = valor.strip()
        tamanho = len(valor)

        if tamanho < 20 or tamanho > 300:
            raise ValueError("A sinopse deve ter entre 20 e 300 letras")

        self._sinopse = valor

    @property
    def autor(self) -> str:
        return self._autor
    
    @autor.setter
    def autor(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O nome do autor deve ser do tipo string.")
        
        valor = valor.strip()
        tamanho = len(valor)

        if tamanho < 3 or tamanho > 50:
            raise ValueError("O nome do autor deve ter entre 3 e 50 letras")

        self._autor = valor

    @property
    def edicao(self) -> int:
        return self._edicao
    
    @edicao.setter
    def edicao(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("A edição deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("A edição não pode ser negativa.")

        self._edicao = valor

    @property
    def ano_publicacao(self) -> int:
        return self._ano_publicacao
    
    @ano_publicacao.setter
    def ano_publicacao(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("O ano de publicação deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("O ano de publicação não pode ser negativo.")

        self._ano_publicacao = valor

    @property
    def local_publicacao(self) -> str:
        return self._local_publicacao
    
    @local_publicacao.setter
    def local_publicacao(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O local de publicação deve ser do tipo string.")
        
        valor = valor.strip()
        tamanho = len(valor)

        if tamanho < 3 or tamanho > 100:
            raise ValueError("O local de publicação deve ter entre 3 e 100 letras")

        self._local_publicacao = valor

    @property
    def idioma(self) -> str:
        return self._idioma
    
    @idioma.setter
    def idioma(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O idioma deve ser do tipo string.")
        
        valor = valor.strip()
        tamanho = len(valor)

        if tamanho < 3 or tamanho > 100:
            raise ValueError("O idioma deve ter entre 3 e 100 letras")

        self._idioma = valor

    @property
    def nota_avaliacao(self) -> float:
        return self._nota_avaliacao
    
    @nota_avaliacao.setter
    def nota_avaliacao(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("A nota de avaliação deve ser do tipo inteiro ou float.")
        if valor < 0:
            raise ValueError("A nota de avaliação não pode ser negativa.")

        self._nota_avaliacao = float(valor)

    """
    média das notas
    """
    def _calcular_nota_avaliacao(self) -> float:
        nota = 0.0
        
        if self._avaliacoes == []:
            return nota
        
        numero_de_avaliacoes = len(self)
        nota = sum(avaliacao.nota for avaliacao in self._avaliacoes) / numero_de_avaliacoes

        return nota

    @property
    def avaliacoes(self) -> tuple[AvaliacaoExemplar, ...]:
        return tuple(self._avaliacoes)

    @avaliacoes.setter
    def avaliacoes(self, valor):
        if not isinstance(valor, list):
            raise TypeError("As avaliações devem estar dentro de uma lista.")
        
        for avaliacao in valor:
            if not isinstance(avaliacao, AvaliacaoExemplar):
                raise TypeError("Todas as avaliações devem ser do tipo AvaliacaoExemplar.")

        self._avaliacoes = valor.copy()

    def __repr__(self) -> str:
        return f"Exemplar(id = {self.id}, titulo = {self.titulo}, subtitulo = {self.subtitulo}, sinopse = {self.sinopse}, autor = {self.autor}, edicao = {self.edicao}, ano_publicacao = {self.ano_publicacao}, local_publicacao = {self.local_publicacao}, idioma = {self.idioma}, nota_avaliacao = {self.nota_avaliacao}, avaliacoes = {self.avaliacoes})"

    def __str__(self) -> str:
        lista_formatada = ""
        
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

    def __len__(self) -> int:
        return len(self.avaliacoes)