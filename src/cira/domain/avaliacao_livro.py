"""Módulo que define a entidade de domínio AvaliacaoLivro."""

class AvaliacaoLivro:
    """Representa a avaliação do estado físico (desgaste) de um livro.

    Atributos:
        id (int): Identificador único da avaliação.
        livro_id (int): Identificador do livro avaliado.
        nota_desgaste (float): Nota de conservação/desgaste do livro (0 a 10).
        descricao (str): Comentário descritivo sobre o estado físico do livro.
    """

    def __init__(
        self,
        id: int,
        livro_id: int,
        nota_desgaste: int | float,
        descricao: str,
    ):
        self.id = id
        self.livro_id = livro_id
        self.nota_desgaste = nota_desgaste
        self.descricao = descricao

    @property
    def id(self):
        """Retorna o identificador da avaliação."""
        return self._id

    @id.setter
    def id(self, valor: int):
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("O id da avaliação do livro deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("O id da avaliação do livro não pode ser negativo.")
        self._id = valor

    @property
    def livro_id(self) -> int:
        return self._livro_id

    @livro_id.setter
    def livro_id(self,valor: int) -> None:
        if isinstance(valor,bool) or not isinstance(valor,int):
            raise TypeError("O id do livro avaliado deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("O id do livro avaliado não pode ser negativo.")
        self._livro_id = valor


    @property
    def nota_desgaste(self):
        """Retorna a nota de desgaste do livro."""
        return self._nota_desgaste

    @nota_desgaste.setter
    def nota_desgaste(self, valor: int | float) -> None:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("A nota de desgaste deve ser do tipo inteiro ou float.")
        if valor < 0 or valor > 10:
            raise ValueError("A nota de desgaste deve estar entre 0 e 10.")
        self._nota_desgaste = float(valor)

    @property
    def descricao(self) -> str:
        """Retorna a descrição da avaliação."""
        return self._descricao

    @descricao.setter
    def descricao(self, valor: str):
        if not isinstance(valor, str):
            raise TypeError("A descrição da avaliação deve ser do tipo string.")
        texto = valor.strip()
        if len(texto) < 3 or len(texto) > 200:
            raise ValueError("A descrição da avaliação deve ter entre 3 e 200 caracteres.")
        self._descricao = texto

    def __eq__(self, outro):
        if not isinstance(outro, AvaliacaoLivro):
            raise TypeError("A comparação só pode ser feita entre objetos da classe AvaliacaoLivro.")
        return self.id == outro.id

    def __repr__(self) -> str:
        return (
            f"AvaliacaoLivro(id={self.id}, "
            f"nota_desgaste={self.nota_desgaste}, "
            f"descricao={self.descricao!r})"
        )

    def __str__(self) -> str:
        return (
            f"Avaliação do Livro (ID: {self.id}) | "
            f"Nota de desgaste: {self.nota_desgaste:.1f}/10 | "
            f"Descrição: {self.descricao}"
        )