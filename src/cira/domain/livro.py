"""Módulo que define as entidades de domínio Livro e LivroDesejado."""

from datetime import datetime

from .avaliacao_livro import AvaliacaoLivro


class Livro:
    """Representa um livro pertencente a um usuário disponível."""

    def __init__(
        self,
        id: int,
        dono: object | None = None,
        avaliacoes: list[AvaliacaoLivro] | None = None,
        trocas: list[object] | None = None,
    ) -> None:
        self.id = id
        self.dono = dono
        self._avaliacoes: list[AvaliacaoLivro] = []
        self._trocas: list[object] = []

        if avaliacoes is not None:
            for av in avaliacoes:
                self.adicionar_av(av)

        if trocas is not None:
            for troca in trocas:
                self.adicionar_troca(troca)

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, valor: int):
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("O id do livro deve ser do tipo inteiro.")
        if valor < 0:
            raise ValueError("O id do livro não pode ser negativo.")
        self._id = valor

    @property
    def dono(self):
        return self._dono

    @dono.setter
    def dono(self, valor: object | None):
        self._dono = valor

    @property
    def nota(self) -> float:
        return self.calcular_nota()

    @property
    def avaliacoes(self):
        return self._avaliacoes.copy()

    @property
    def trocas(self):
        return self._trocas.copy()

    def adicionar_av(self, av: AvaliacaoLivro):
        if not isinstance(av, AvaliacaoLivro):
            raise TypeError("A avaliação deve ser uma instância de AvaliacaoLivro.")
        for existente in self._avaliacoes:
            if existente.id == av.id:
               raise ValueError(f"Já existe uma avaliação com id {av.id} neste livro.")
        self._avaliacoes.append(av)

    def calcular_nota(self) -> float:
        if not self._avaliacoes:
            return 0.0
        soma = 0.0
        for av in self._avaliacoes:
            soma += av.nota_desgaste
        return round(soma / len(self._avaliacoes), 2)

    def transferir_para(self, novo_dono):
        if novo_dono is None:
            raise ValueError("O novo dono do livro não pode ser None.")
        if self._dono is not None and novo_dono == self._dono:
            raise ValueError("O livro já pertence a este usuário.")
        self._dono = novo_dono

    def adicionar_troca(self, troca):
        if troca is None:
            raise ValueError("A troca não pode ser None.")
        if troca in self._trocas:
            raise ValueError("Esta troca já está registrada neste livro.")
        self._trocas.append(troca)

    def resumo(self):
        dono_info = getattr(self._dono, "nome", str(self._dono)) if self._dono else "Sem dono"
        return (
            f"Livro #{self.id} | Dono: {dono_info} | "
            f"Nota desgaste: {self.nota:.1f}/10 ({len(self)} avaliações) | "
            f"Trocas: {len(self._trocas)}"
        )

    def __len__(self) -> int:
        return len(self._avaliacoes)

    def __getitem__(self, index: int):
        return self._avaliacoes[index]

    def __eq__(self, outro: object):
        if not isinstance(outro, Livro):
            return NotImplemented
        return self.id == outro.id

    def __repr__(self) -> str:
        return (
            f"Livro(id={self.id}, dono={self.dono!r}, "
            f"nota={self.nota}, total_avaliacoes={len(self)})"
        )

    def __str__(self) -> str:
        return self.resumo()


class LivroDesejado(Livro):
    """Especializa Livro para representar um item registrado na lista de desejos."""

    def __init__(
        self,
        id: int,
        data_desejo: datetime | None = None,
        dono: object | None = None,
        avaliacoes: list[AvaliacaoLivro] | None = None,
        trocas: list[object] | None = None,
    ):
        super().__init__(id=id, dono=dono, avaliacoes=avaliacoes, trocas=trocas)
        self.data_desejo = data_desejo if data_desejo is not None else datetime.now()

    @property
    def data_desejo(self):
        return self._data_desejo

    @data_desejo.setter
    def data_desejo(self, valor: datetime):
        if not isinstance(valor, datetime):
            raise TypeError("A data_desejo deve ser uma instância de datetime.")
        self._data_desejo = valor

    def resumo(self):
        data_fmt = self._data_desejo.strftime("%d/%m/%Y %H:%M")
        return f"Livro Desejado #{self.id} | Adicionado em: {data_fmt} | Nota alvo: {self.nota:.1f}/10"

    def __repr__(self):
        return (
            f"LivroDesejado(id={self.id}, "
            f"data_desejo={self.data_desejo!r}, "
            f"dono={self.dono!r})"
        )