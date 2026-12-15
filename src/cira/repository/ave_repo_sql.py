import sqlite3

from cira.domain import AvaliacaoExemplar
from .repository import Repository
from .repository_sql import RepoSQL

# OBS: remover a checagem de id de exemplar daqui e pegar de alguma forma pelo service de exemplar
# Adicionar o cálculo de nota

class AveRepoSQL(Repository, RepoSQL):
    def __init__(self):
        super().__init__()
        super().criar_tabela_avaliacoes_exemplar()
    
    def salvar(              
        self,            
        exemplar_id: int,
        nota:        float,
        descricao:   str
    ) -> dict:
        self._cur.execute("""
        SELECT * FROM exemplares WHERE id = ?
        """, (exemplar_id,))    
    
        exemplar = self._cur.fetchone()

        if not exemplar:
            raise ValueError("Não há exemplar com esse id, logo não é possível criar a avaliação")
        
        self._cur.execute("""
        INSERT INTO avaliacoes_exemplar (exemplar_id, nota, descricao) 
        VALUES (?, ?, ?)
        """, (exemplar_id, nota, descricao))    
    
        id_recem_inserido = self._cur.lastrowid

        self._cur.execute("""
        UPDATE exemplares
        SET nota_avaliacao = (
            SELECT AVG(nota)
            from avaliacoes_exemplar
        )
        """)

        self._con.commit()

        return self.listar_por_id(id = id_recem_inserido)

    def listar_por_id(self, id: int) ->dict:
        self._cur.execute("""
        SELECT * FROM avaliacoes_exemplar WHERE id_avaliacao = ?
        """, (id,))

        ave = self._cur.fetchone()

        return dict(ave)
    
    def listar(self) -> list[dict]:
        pass