"""O widget do iPhone: a semana que ele lê, as marcas que ele manda e a chave que ele usa."""
import re

import pytest

from conftest import texto
from estudos import plano
from estudos.telas.iphone import SCRIPT
from test_entrada import CASA, DeFora, app, codigo, dona  # noqa: F401  (o site na internet, com a senha já criada)
from conftest import QUARTA

HOJE = QUARTA.date()


class Widget:
    """Faz os mesmos pedidos que iphone/estudos.js faz."""

    def __init__(self, app, chave):
        self.site, self.cabecalho = app.test_client(), {"X-Chave": chave}

    def semana(self):
        return self.site.get("/iphone/semana", headers=self.cabecalho, base_url=f"https://{CASA}")

    def marcar(self, numero, feita):
        return self.site.post(f"/iphone/tarefas/{numero}", json={"feita": feita}, headers=self.cabecalho, base_url=f"https://{CASA}")


def nova_chave(dona):
    html = dona.enviar("/iphone/chave").get_data(as_text=True)
    return re.search(r'id="chave">([\w-]{43})<', html)[1]


@pytest.fixture
def widget(app, dona):
    return Widget(app, nova_chave(dona))


def numero(con, titulo):
    return con.execute("SELECT id FROM tarefas WHERE titulo = ? ORDER BY dia LIMIT 1", (titulo,)).fetchone()["id"]


def test_a_semana_vem_com_prazo_prioridade_e_situacao(widget):
    lida = widget.semana().json
    assert lida["semana"] == "11 a 17 de janeiro"
    feitas = [t["feita"] for t in lida["tarefas"]]
    assert True in feitas and False in feitas and feitas == sorted(feitas)  # as que faltam vêm primeiro
    busca = next(t for t in lida["tarefas"] if t["titulo"] == "Busca binária")
    assert busca["quando"].startswith("hoje") and busca["prioridade"] in plano.PRIORIDADES.values() and not busca["feita"]
    assert any(t["atrasada"] for t in lida["tarefas"])


def test_marcar_no_widget_muda_no_site_e_o_contrario(app, con, dona, widget):
    n = numero(con, "Busca binária")
    ver = lambda: next(t["feita"] for t in widget.semana().json["tarefas"] if t["id"] == n)
    assert widget.marcar(n, True).json == {"feita": True} and ver()
    t = plano.uma(con, HOJE, n)
    assert t["situacao"] == "feita" and t["estudados"] == 0  # não inventa tempo de estudo
    assert widget.marcar(n, True).status_code == 200         # repetir não muda nada
    assert widget.marcar(n, False).json == {"feita": False} and not ver()
    dona.enviar(f"/tarefas/{n}/situacao", situacao="feita", minutos="30")
    assert ver()
    widget.marcar(n, False)
    assert plano.uma(con, HOJE, n)["estudados"] == 30        # o que foi digitado no site não se perde por um toque


def test_tarefa_nova_no_site_aparece_no_widget(dona, widget):
    dona.enviar("/tarefas/nova", titulo="Rever o caderno", dia="2027-01-15", hora="08:00", minutos="20", prioridade="1")
    nova = next(t for t in widget.semana().json["tarefas"] if t["titulo"] == "Rever o caderno")
    assert (nova["quando"], nova["prioridade"]) == ("sex 08:00", "alta")


def test_marcar_com_o_cronometro_ligado_guarda_o_tempo(app, con, dona, widget):
    n = numero(con, "Busca binária")
    dona.enviar(f"/foco/comecar/{n}")
    from datetime import timedelta
    app.hora["agora"] += timedelta(minutes=20)
    widget.marcar(n, True)
    t = plano.uma(con, HOJE, n)
    assert (t["situacao"], t["estudados"]) == ("feita", 20)


def test_sem_a_chave_certa_nada(app, con, dona, widget):
    antes = list(con.iterdump())
    for chave in ("", "chute", "x" * 43, "ç"):
        fora = Widget(app, chave.encode().decode("latin-1"))
        assert fora.semana().status_code == 401 and "tarefas" not in fora.semana().json
        assert fora.marcar(1, True).status_code == 401
    assert list(con.iterdump()) == antes


def test_a_chave_so_serve_para_o_widget(app, widget):
    for endereco in ("/", "/ajustes", "/tarefas"):
        resposta = widget.site.get(endereco, headers=widget.cabecalho, base_url=f"https://{CASA}")
        assert resposta.status_code == 302 and "/entrar" in resposta.headers["Location"]


def test_trocar_e_cancelar_a_chave(app, con, dona, widget):
    assert widget.cabecalho["X-Chave"] not in "\n".join(con.iterdump())  # o banco só tem o resumo
    outro = Widget(app, nova_chave(dona))
    assert widget.semana().status_code == 401 and outro.semana().status_code == 200
    assert "A chave foi cancelada." in texto(dona.enviar("/iphone/desligar"))
    assert outro.semana().status_code == 401


@pytest.mark.parametrize("corpo", ["", "null", "[]", '"x"', '{"feita": 1}', '{"feita": "sim"}'])
def test_pedido_estranho_nao_muda_nada(app, con, widget, corpo):
    resposta = widget.site.post("/iphone/tarefas/1", data=corpo, headers=widget.cabecalho, base_url=f"https://{CASA}")
    assert resposta.status_code == 400
    assert widget.marcar(99999, True).status_code == 404


def test_o_codigo_do_widget_tem_o_endereco_e_nenhuma_chave(dona, widget):
    html = dona.abrir("/iphone").get_data(as_text=True)
    assert f"https://{CASA}" in html and widget.cabecalho["X-Chave"] not in html
    assert SCRIPT.read_text("utf-8").count("ENDERECO") == 1


def test_a_primeira_vez_do_widget_nao_depende_de_arquivo():
    """No iPhone, ler um arquivo que não existe devolve null, e não um erro como diz a documentação."""
    codigo = SCRIPT.read_text("utf-8")
    assert codigo.index("fileExists(lugar)") < codigo.index("readString(lugar)")
