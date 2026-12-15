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
            SELECT
                exe.id AS id,
                exe.titulo,
                exe.subtitulo,
                exe.sinopse,
                exe.autor,
                exe.edicao,
                exe.ano_publicacao,
                exe.local_publicacao,
                exe.idioma,
                exe.nota_avaliacao,
                ave.id_avaliacao AS id_avaliacao,
                ave.exemplar_id,
                ave.nota,
                ave.descricao
            FROM exemplares exe
            LEFT JOIN avaliacoes_exemplar ave
                ON exe.id = ave.exemplar_id
        """)

        exemplares = self._cur.fetchall()
        resultado_formatado = {}

        for linha in exemplares:
            exemplar_id = linha["id"]

            if exemplar_id not in resultado_formatado:
                resultado_formatado[exemplar_id] = {
                    "id": linha["id"],
                    "titulo": linha["titulo"],
                    "subtitulo": linha["subtitulo"],
                    "sinopse": linha["sinopse"],
                    "autor": linha["autor"],
                    "edicao": linha["edicao"],
                    "ano_publicacao": linha["ano_publicacao"],
                    "local_publicacao": linha["local_publicacao"],
                    "idioma": linha["idioma"],
                    "avaliacoes": [],
                    "nota_avaliacao": linha["nota_avaliacao"]
                }

            if linha["id_avaliacao"] is not None:
                resultado_formatado[exemplar_id]["avaliacoes"].append({
                    "id_avaliacao": linha["id_avaliacao"],
                    "exemplar_id": linha["exemplar_id"],
                    "nota": linha["nota"],
                    "descricao": linha["descricao"]
                })

        return list(resultado_formatado.values())
