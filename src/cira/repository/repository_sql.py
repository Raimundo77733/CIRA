import sqlite3
from pathlib import Path


class RepoSQL:
    def __init__(self):
        self._caminho_db = Path("databases/sqlite3.db")
        self._con = sqlite3.connect(self._caminho_db)
        self._con.row_factory = sqlite3.Row
        self._cur = self._con.cursor()

    def criar_tabela_exemplar(self):
        self._cur.execute("""
            CREATE TABLE IF NOT EXISTS exemplares (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                subtitulo TEXT NOT NULL,
                sinopse TEXT NOT NULL,
                autor TEXT NOT NULL,
                edicao INTEGER,
                ano_publicacao INTEGER,
                local_publicacao TEXT NOT NULL,
                idioma TEXT NOT NULL,
                nota_avaliacao REAL
            )
        """)

        self._con.commit()

    def criar_tabela_avaliacoes_exemplar(self):
        self._cur.execute("""
        CREATE TABLE IF NOT EXISTS avaliacoes_exemplar (
            id_avaliacao INTEGER PRIMARY KEY AUTOINCREMENT,
            exemplar_id INTEGER,
            nota REAL,
            descricao TEXT NOT NULL,
            FOREIGN KEY (exemplar_id) references exemplares(id)
        )
        """)

        self._con.commit()