import sqlite3

from cira.domain import AvaliacaoExemplar, Exemplar
from .repository import Repository
from .repository_sql import RepoSQL

class ExemplarRepoSQL(Repository, RepoSQL):
    def __init__(self):
        super().__init__()
        super().criar_tabela_exemplar()
        super().criar_tabela_avaliacoes_exemplar()
    
    def salvar(              
        self,            
        titulo:           str,                      
        subtitulo:        str,          
        sinopse:          str,            
        autor:            str,      
        edicao:           int,             
        ano_publicacao:   int,      
        local_publicacao: str,   
        idioma:           str,
        avaliacoes:       list[AvaliacaoExemplar],          
        nota_avaliacao:   float,      
    ) -> dict:
        self._cur.execute("""
        INSERT INTO exemplares (titulo, subtitulo, sinopse, autor, edicao, ano_publicacao, local_publicacao, idioma, nota_avaliacao) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (titulo, subtitulo, sinopse, autor, edicao, ano_publicacao, local_publicacao, idioma, nota_avaliacao))    
    
        id_recem_inserido = self._cur.lastrowid

        self._con.commit()

        return self.listar_por_id(id = id_recem_inserido)

    def listar_por_id(self, id: int) ->dict:
        self._cur.execute("""
        SELECT * FROM exemplares WHERE id = ?
        """, (id,))    
    
        exemplar = self._cur.fetchone()

        return dict(exemplar)
    
    def listar(self) -> list[dict]:
        self._cur.execute("""
        SELECT * FROM exemplares
        """)

        exemplares = self._cur.fetchall()
        exemplares = [dict(exemplar) for exemplar in exemplares]
        print(exemplares)

        return exemplares
