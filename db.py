import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext

# Conectar ao banco de dados
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row # Para forçar o sqlite a retornar dicionários
    return g.db

# Fechar a conexão com o banco de dados
def close_db():
    db = g.pop("db", None)
    if db is not None:
        db.close()

# Executar as DDLs
def init_db_command():
    # Lê o conteúdo do schema
    schema = Path(__file__).with_name("schema.sql").read_text()
    # conecta ao db
    db = get_db()
    #executa o contúdo do schemasql
    db.executescript(schema)
    db.commit()