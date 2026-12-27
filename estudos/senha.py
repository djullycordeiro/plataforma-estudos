"""A senha do site, usada quando ele está na internet.

A senha não fica guardada em lugar nenhum. O banco tem só um resumo dela (o nome técnico é hash): dá para
conferir se uma senha é a certa, mas não para descobrir qual é.

No primeiro acesso ainda não há senha. Para ninguém criar uma antes de você, o site sorteia um código e o
escreve em dados/codigo-de-acesso.txt, que só a dona dos arquivos consegue ler.
"""
import hashlib
import hmac
import secrets
from datetime import timedelta
from pathlib import Path

from flask import current_app, session
from werkzeug.security import check_password_hash, generate_password_hash

MENOR, MAIOR = 10, 200
ERROS, ERROS_DE_TODOS, MINUTOS = 5, 40, 15  # erros de um mesmo endereço, e de todos juntos, em 15 minutos
LETRAS = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # sem 0, O, 1, I e L, que se confundem


def _resumo(con):
    linha = con.execute("SELECT valor FROM ajustes WHERE chave = 'senha'").fetchone()
    return linha["valor"] if linha else None


# ---------- criar e trocar ----------

def criada(con):
    return _resumo(con) is not None


def problema(nova, repetida):
    """O que há de errado com a senha escolhida, ou None."""
    if len(nova) < MENOR:
        return f"Use pelo menos {MENOR} caracteres. Uma frase curta serve."
    if len(nova) > MAIOR:
        return f"Use no máximo {MAIOR} caracteres."
    if len(set(nova)) < 5:
        return "Esta é fácil de adivinhar. Use mais caracteres diferentes."
    if nova != repetida:
        return "As duas não estão iguais."
    return None


def guardar(con, nova):
    """Vale para criar e para trocar. Nos outros aparelhos, vai ser preciso entrar de novo."""
    with con:
        con.execute("INSERT INTO ajustes (chave, valor) VALUES ('senha', ?)"
                    " ON CONFLICT (chave) DO UPDATE SET valor = excluded.valor", (generate_password_hash(nova),))
        con.execute("DELETE FROM senhas_erradas")
    _arquivo().unlink(missing_ok=True)  # o código só serve uma vez


# ---------- o código do primeiro acesso ----------

def _arquivo():
    return Path(current_app.config["BANCO"]).parent / "codigo-de-acesso.txt"


def codigo_de_acesso(sortear=False):
    """O código que está valendo. Com "sortear", cria um se não houver."""
    arquivo = _arquivo()
    if sortear and not arquivo.exists():
        arquivo.write_text("-".join("".join(secrets.choice(LETRAS) for _ in range(4)) for _ in range(3)), "utf-8")
    return arquivo.read_text("utf-8").strip() if arquivo.exists() else None


def codigo_certo(digitado):
    limpar = lambda texto: "".join(c for c in texto.upper() if c in LETRAS)
    valendo = codigo_de_acesso()
    return bool(valendo) and hmac.compare_digest(limpar(digitado), limpar(valendo))


def esquecer(con):
    """Apaga a senha e sorteia outro código. Só quem tem acesso aos arquivos consegue pedir isso (veja comandos.py)."""
    with con:
        con.execute("DELETE FROM ajustes WHERE chave = 'senha'")
    _arquivo().unlink(missing_ok=True)
    return codigo_de_acesso(sortear=True)


# ---------- entrar ----------

def confere(con, digitada):
    resumo = _resumo(con)
    return bool(resumo) and check_password_hash(resumo, digitada[:MAIOR])


def barrado(con, de, agora):
    """Este endereço, ou todos juntos, erraram demais há pouco?"""
    meus, todos = con.execute("SELECT COALESCE(SUM(de = ?), 0), COUNT(*) FROM senhas_erradas WHERE quando > ?",
                              (de, (agora - timedelta(minutes=MINUTOS)).isoformat())).fetchone()
    return meus >= ERROS or todos >= ERROS_DE_TODOS


def anotar_erro(con, de, agora):
    with con:
        con.execute("DELETE FROM senhas_erradas WHERE quando < ?", ((agora - timedelta(days=1)).isoformat(),))
        con.execute("INSERT INTO senhas_erradas (quando, de) VALUES (?, ?)", (agora.isoformat(), de))


# ---------- a chave do iPhone ----------
# O widget não sabe digitar senha. Ele manda uma chave sorteada, e o banco também guarda só o resumo dela

def criar_chave(con):
    """Uma chave nova. A anterior, se havia, para de valer."""
    chave = secrets.token_urlsafe(32)
    with con:
        con.execute("INSERT INTO ajustes (chave, valor) VALUES ('chave_do_iphone', ?)"
                    " ON CONFLICT (chave) DO UPDATE SET valor = excluded.valor", (_curto(chave),))
    return chave


def apagar_chave(con):
    with con:
        con.execute("DELETE FROM ajustes WHERE chave = 'chave_do_iphone'")


def tem_chave(con):
    return con.execute("SELECT 1 FROM ajustes WHERE chave = 'chave_do_iphone'").fetchone() is not None


def chave_certa(con, chave):
    linha = con.execute("SELECT valor FROM ajustes WHERE chave = 'chave_do_iphone'").fetchone()
    return linha is not None and hmac.compare_digest(_curto(chave), linha["valor"])


def _curto(chave):
    """Uma chave sorteada é longa demais para alguém adivinhar, então este resumo rápido basta. O da senha é lento de propósito."""
    return hashlib.sha256(chave.encode()).hexdigest()


# ---------- quem está dentro ----------

def _marca(con):
    """Vai no cookie de quem entrou. Muda quando a senha muda, e com isso os outros aparelhos saem."""
    return hashlib.sha256((_resumo(con) or "").encode()).hexdigest()[:32]


def abrir_porta(con):
    session.clear()
    session.permanent = True  # continua valendo depois de fechar o navegador (o prazo está em __init__.py)
    session["entrou"] = _marca(con)


def entrou(con):
    return criada(con) and hmac.compare_digest(session.get("entrou", ""), _marca(con))
