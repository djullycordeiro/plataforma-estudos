"""As portas do site: quem entra, o que pode ser enviado e o que o navegador pode carregar."""
import hmac
import os
import secrets

from flask import abort, current_app, redirect, request, session, url_for

from . import senha
from .banco import banco

NESTE_PC = {"127.0.0.1", "::1"}
NOMES = {"127.0.0.1", "localhost"}

# O que abre sem senha: a própria porta e os arquivos de aparência, que não têm nada seu
LIVRES = {"static", "entrada.entrar", "entrada.conferir"}
# O que o widget do iPhone pede. Em vez da senha, ele manda uma chave (veja telas/iphone.py)
COM_CHAVE = {"iphone.semana", "iphone.marcar"}

CABECALHOS = {
    # Só roda script do próprio site. Mesmo que alguém consiga gravar um <script> em
    # um título, o navegador se recusa a executar.
    "Content-Security-Policy": (
        "default-src 'none'; script-src 'self'; worker-src 'self'; connect-src 'self'; img-src 'self' data:;"
        " style-src 'self' https://fonts.googleapis.com; style-src-attr 'unsafe-inline';"
        " font-src https://fonts.gstatic.com;"
        " form-action 'self'; base-uri 'none'; frame-ancestors 'none'"),
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "same-origin",
}


def chave_secreta(pasta):
    """A chave que assina os cookies. Vem do ambiente ou de um arquivo sorteado aqui, nunca do código."""
    if os.environ.get("ESTUDOS_CHAVE"):
        return os.environ["ESTUDOS_CHAVE"]
    arquivo = pasta / "chave-secreta.txt"
    if not arquivo.exists():
        pasta.mkdir(parents=True, exist_ok=True)
        arquivo.write_text(secrets.token_hex(32), "utf-8")
    return arquivo.read_text("utf-8").strip()


def quem_entra():
    """Neste computador, entra quem está nele. Na internet (ESTUDOS_ENDERECO definido), só quem tem a senha."""
    casa = current_app.config["ENDERECO"]
    if not casa:
        if request.remote_addr not in NESTE_PC or request.host.split(":")[0] not in NOMES:
            abort(403)
    elif request.host != casa:
        abort(400, "Este não é o endereço do site.")
    if request.endpoint in COM_CHAVE:
        if not senha.chave_certa(banco(), request.headers.get("X-Chave", "")):
            return {"erro": "A chave não vale."}, 401
    elif casa and request.endpoint not in LIVRES and not senha.entrou(banco()):
        voltar = request.full_path.rstrip("?") if request.method == "GET" and request.endpoint else None
        return redirect(url_for("entrada.entrar", volta=voltar))


def de_onde():
    """O endereço de rede da visita. No PythonAnywhere ele vem neste cabeçalho, porque há um porteiro na frente do site."""
    return (current_app.config["ENDERECO"] and request.headers.get("X-Real-IP")) or request.remote_addr or ""


def codigo():
    """Código secreto que vai dentro de cada formulário (o nome técnico é token CSRF)."""
    if "codigo" not in session:
        session["codigo"] = secrets.token_urlsafe(32)
    return session["codigo"]


def conferir_codigo():
    """Recusa envios que não saíram de uma página deste site.

    Sem isso, outro site aberto no mesmo navegador poderia mandar um formulário para cá
    e apagar tarefas em seu nome.
    """
    if request.method == "POST" and request.endpoint not in COM_CHAVE:  # sem cookie não há o que outro site aproveitar
        guardado = session.get("codigo", "")
        enviado = request.form.get("codigo", "")
        if not guardado or not hmac.compare_digest(enviado.encode(), guardado.encode()):
            abort(400, "Este formulário perdeu a validade. Volte, atualize a página e envie de novo.")


def por_cabecalhos(resposta):
    for nome, valor in CABECALHOS.items():
        resposta.headers.setdefault(nome, valor)
    if resposta.mimetype == "text/html":
        resposta.headers["Cache-Control"] = "private, no-cache"
    if current_app.config["ENDERECO"]:
        resposta.headers["Strict-Transport-Security"] = "max-age=31536000"  # o navegador só volta por HTTPS
        resposta.headers["X-Robots-Tag"] = "noindex, nofollow"              # fora do Google
    return resposta