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
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

# Executar as DDLs
@click.command("init-db")
@with_appcontext
def init_db_command():
    schema = Path(__file__).with_name(
        "schema.sql"
    ).read_text(encoding="utf-8")

    db = get_db()
    db.executescript(schema)
    db.commit()

    click.echo("Banco de dados inicializado com sucesso!")

def init_app(app):
    app.teardown_appcontext(close_db)
    #adiciona um comando para que seja possível iniciar o DB pelo CLI
    app.cli.add_command(init_db_command)