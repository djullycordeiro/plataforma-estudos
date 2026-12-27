"""Comandos para digitar no console de onde o site está instalado, dentro da pasta do projeto.

    flask --app estudos esqueci-a-senha            apaga a senha e mostra um código para criar outra
    flask --app estudos mudou-para <endereço>      avisa, em todas as páginas daqui, que o site mudou de lugar

Não há botão para eles no site de propósito: quem chega ao console já provou que os arquivos são seus.
"""
import click
from flask import Blueprint

from . import senha
from .banco import banco

comandos = Blueprint("comandos", __name__, cli_group=None)


@comandos.cli.command("esqueci-a-senha")
def esqueci_a_senha():
    """Apaga a senha e mostra um código para criar outra."""
    click.echo(f"Abra o site e use este código para criar a senha nova: {senha.esquecer(banco())}")


@comandos.cli.command("mudou-para")
@click.argument("endereco", default="")
def mudou_para(endereco):
    """Mostra em todas as páginas daqui o endereço novo do site. Sem endereço, tira o aviso."""
    con = banco()
    with con:
        con.execute("DELETE FROM ajustes WHERE chave = 'mudou_para'")
        if endereco:
            con.execute("INSERT INTO ajustes (chave, valor) VALUES ('mudou_para', ?)", (endereco,))
    click.echo(f"Aviso ligado: {endereco}" if endereco else "Aviso desligado.")
