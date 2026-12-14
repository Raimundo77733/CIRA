from .avaliacao_usuario import AvaliacaoUsuario
from .endereco import Endereco
from .livro import Livro
from .troca import Troca


class Usuario:
    """Representa um participante do sistema CIRA.

    Guarda os dados cadastrais e os relacionamentos do usuário
    (endereços, livros, trocas e avaliações recebidas). A nota é
    calculada a partir das avaliações recebidas.
    """

    def __init__(
        self, 
        cpf     : str, 
        apelido : str, 
        nome    : str
    ):
        self._cpf:          str = self._validar_cpf(cpf)
        self.apelido:       str = apelido  
        self.nome:          str = nome        
        self._nota:         float = 0.0
        self._enderecos:    list[Endereco] = []
        self._livros:       list[Livro] = []
        self._trocas:       list[Troca] = []
        self._avaliacoes:   list[AvaliacaoUsuario] = []

    # ---------- Propriedades ----------

    @property
    def cpf(self) -> str:
        """CPF do usuário (somente leitura)."""
        return self._cpf

    @property
    def apelido(self) -> str:
        """Apelido do usuário."""
        return self._apelido

    @apelido.setter
    def apelido(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O apelido não pode ser vazio.")
        self._apelido = valor.strip()

    @property
    def nome(self) -> str:
        """Nome completo do usuário."""
        return self._nome

    @nome.setter
    def nome(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O nome não pode ser vazio.")
        self._nome = valor.strip()

    @property
    def nota(self) -> float:
        """Nota de avaliação (somente leitura, média das avaliações)."""
        return self._nota

    @property
    def enderecos(self) -> tuple:
        """Endereços do usuário (cópia imutável)."""
        return tuple(self._enderecos)

    @property
    def livros(self) -> tuple:
        """Livros do usuário (cópia imutável)."""
        return tuple(self._livros)

    @property
    def trocas(self) -> tuple:
        """Trocas das quais o usuário participa (cópia imutável)."""
        return tuple(self._trocas)

    @property
    def avaliacoes(self) -> tuple:
        """Avaliações recebidas pelo usuário (cópia imutável)."""
        return tuple(self._avaliacoes)

    # ---------- Metodos ----------

    def adicionar_endereco(self, endereco) -> None:
        """Associa um endereço ao usuário."""
        if endereco is None:
            raise ValueError("Endereço inválido.")
        self._enderecos.append(endereco)

    def adicionar_livro(self, livro) -> None:
        """Adiciona um livro ao acervo do usuário (sem duplicar)."""
        if livro is None:
            raise ValueError("Livro inválido.")
        if livro in self._livros:
            raise ValueError("Este livro já pertence ao usuário.")
        self._livros.append(livro)

    def remover_livro(self, livro) -> None:
        """Remove um livro do acervo do usuário."""
        if livro not in self._livros:
            raise ValueError("Este livro não pertence ao usuário.")
        self._livros.remove(livro)

    def registrar_troca(self, troca) -> None:
        """Registra uma troca da qual o usuário participa."""
        if troca is None:
            raise ValueError("Troca inválida.")
        self._trocas.append(troca)

    def receber_avaliacao(self, avaliacao) -> None:
        """Registra uma avaliação recebida e recalcula a nota."""
        if avaliacao is None:
            raise ValueError("Avaliação inválida.")
        self._avaliacoes.append(avaliacao)
        self._recalcular_nota()

    # ---------- Internos ----------

    def _recalcular_nota(self) -> None:
        """Atualiza a nota como a média das avaliações recebidas."""
        if not self._avaliacoes:
            self._nota = 0.0
            return
        total = sum(a.nota for a in self._avaliacoes)
        self._nota = total / len(self._avaliacoes)

    @staticmethod
    def _validar_cpf(cpf: str) -> str:
        """Remove pontuação e confirma que o CPF tem 11 dígitos."""
        apenas_digitos = "".join(c for c in cpf if c.isdigit())
        if len(apenas_digitos) != 11:
            raise ValueError("CPF deve conter 11 dígitos.")
        return apenas_digitos

    # ---------- Representação e igualdade ----------

    def __eq__(self, outro: object) -> bool:
        """Dois usuários são o mesmo se tiverem o mesmo CPF."""
        if not isinstance(outro, Usuario):
            return NotImplemented
        return self._cpf == outro._cpf

    def __hash__(self) -> int:
        return hash(self._cpf)

    def __repr__(self) -> str:
        return f"Usuario(apelido={self._apelido!r}, nota={self._nota:.1f})"