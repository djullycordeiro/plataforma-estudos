"""Plataforma de estudos: aqui as peças se juntam e viram o site.

Ordem boa para ler o código: este arquivo, migracoes/001_inicio.sql, banco.py,
plano.py, cronometro.py, questoes.py, fontes.py, analise.py, sugestoes.py,
pratica.py, formulas.py, aulas.py, catalogo.py, seguranca.py, senha.py e depois
a pasta telas, uma tela por arquivo.
"""
import os
from datetime import timedelta
from pathlib import Path

from flask import Flask, render_template

from . import banco, cronometro, datas, escrita, exemplo, letras, plano, questoes, relogio, seguranca, senha
from .comandos import comandos
from .telas import (agenda, ajustes, biblioteca, cursos, entrada, erros, exercicios, foco, hoje, iphone, materias, montar,
                    semana, tarefas, trilhas)

RAIZ = Path(__file__).parent.parent


def criar_app(configuracao=None):
    """Monta o site. "configuracao" troca valores do app.config, e só os testes usam."""
    app = Flask(__name__)
    pasta = Path(os.environ.get("ESTUDOS_DADOS") or RAIZ / "dados")
    no_exemplo = os.environ.get("ESTUDOS_EXEMPLO") == "1"
    # Vazio: o site só abre neste computador. Com um endereço, ele está na internet e pede senha
    endereco = os.environ.get("ESTUDOS_ENDERECO", "")
    app.config.update(
        EXEMPLO=no_exemplo,
        BANCO=pasta / ("exemplo.db" if no_exemplo else "estudos.db"),
        RELOGIO=exemplo.relogio_do_exemplo() if no_exemplo else relogio.hora_certa,
        SESSION_COOKIE_NAME="estudos_exemplo" if no_exemplo else "estudos",
        SESSION_COOKIE_SAMESITE="Lax",
        MAX_CONTENT_LENGTH=1024 * 1024,  # nenhum formulário daqui passa de 1 MB
        PERMANENT_SESSION_LIFETIME=timedelta(days=60),  # quanto tempo você fica dentro sem digitar a senha
        ENDERECO=endereco,
        # Os exercícios de código rodam no computador onde o site está. Isso só é seguro porque quem digita
        # o código é você: na internet, ninguém chega até aqui sem a senha. ESTUDOS_RODA_CODIGO=0 desliga.
        RODA_CODIGO=os.environ.get("ESTUDOS_RODA_CODIGO", "1") == "1",
    )
    app.config.update(configuracao or {})
    if app.config["ENDERECO"]:
        app.config["SESSION_COOKIE_SECURE"] = True  # o cookie só viaja por HTTPS
    if not app.config["SECRET_KEY"]:
        app.config["SECRET_KEY"] = seguranca.chave_secreta(pasta)

    if no_exemplo:
        exemplo.apagar(app.config["BANCO"])
    banco.preparar(app.config["BANCO"])
    if app.config["ENDERECO"]:
        with app.app_context():
            if not senha.criada(banco.banco()):
                senha.codigo_de_acesso(sortear=True)
    if no_exemplo:
        con = banco.conectar(app.config["BANCO"])
        exemplo.preencher(con)
        exemplo.informar_horas(con)
        con.close()

    # O que acontece antes e depois de cada página
    app.before_request(seguranca.quem_entra)
    app.before_request(seguranca.conferir_codigo)
    app.after_request(seguranca.por_cabecalhos)
    app.teardown_appcontext(banco.fechar)

    @app.before_request
    def copia_do_dia():
        if not (app.config["EXEMPLO"] or app.config["TESTING"]):
            banco.copiar_se_preciso(app.config["BANCO"], relogio.hoje())

    # Funções que as páginas podem chamar
    app.jinja_env.trim_blocks = app.jinja_env.lstrip_blocks = True
    app.jinja_env.filters["formatar"] = escrita.formatar
    app.jinja_env.globals.update(
        codigo_do_formulario=seguranca.codigo, largura=letras.largura, datas=datas,
        PRIORIDADES=plano.PRIORIDADES, NIVEIS=questoes.NIVEIS, TIPOS_DE_ERRO=questoes.TIPOS_DE_ERRO,
        TIPOS_EM_CODIGO=questoes.TIPOS_EM_CODIGO,
        dia_de_hoje=relogio.hoje, sessao_aberta=lambda: cronometro.aberta(banco.banco()), endereco_novo=_endereco_novo)

    for tela in (hoje, semana, montar, foco, biblioteca, trilhas, exercicios, erros, materias, cursos, agenda, tarefas, ajustes,
                 iphone, entrada):
        app.register_blueprint(tela.tela)
    app.register_blueprint(comandos)

    for numero, titulo, frase in (
        (400, "Não deu", "O formulário chegou incompleto. Volte e tente de novo."),
        (403, "Só neste PC", "Esta versão abre apenas no computador onde está instalada."),
        (404, "Não achei", "Este endereço não existe, ou o item foi removido."),
        (405, "Não achei", "Este endereço só recebe formulários. Volte para a página anterior."),
        (413, "É muita coisa", "O que você enviou passa de 1 MB."),
        (500, "Deu erro", "O site falhou aqui. O que já estava salvo continua salvo."),
    ):
        app.register_error_handler(numero, _pagina_de_erro(numero, titulo, frase))
    return app


create_app = criar_app  # o comando flask só encontra o site por este nome (veja comandos.py)


def _endereco_novo():
    """Para onde o site mudou, se esta é a cópia que ficou para trás (veja comandos.py)."""
    linha = banco.banco().execute("SELECT valor FROM ajustes WHERE chave = 'mudou_para'").fetchone()
    return linha["valor"] if linha else None


def _pagina_de_erro(numero, titulo, frase):
    def mostrar(erro):
        # abort(400, "texto") traz a própria explicação; sem ela, usa a frase pronta
        texto = erro.description if numero == 400 and "browser" not in str(erro.description) else frase
        return render_template("erro.html", titulo=titulo, frase=texto, numero=numero), numero
    return mostrar
