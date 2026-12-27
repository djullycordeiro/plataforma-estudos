"""Abre o site neste computador.

    python abrir.py            os seus dados, em http://127.0.0.1:5000
    python abrir.py exemplo    uma semana inventada, em http://127.0.0.1:5001

No dia a dia, basta dar dois cliques no abrir.bat, que chama este arquivo.
"""
import logging
import os
import socket
import sys
import threading
import webbrowser


def main(opcoes):
    exemplo = "exemplo" in opcoes
    porta = 5001 if exemplo else 5000
    endereco = f"http://127.0.0.1:{porta}"
    abrir_navegador = "sem-navegador" not in opcoes

    with socket.socket() as s:
        ja_aberto = s.connect_ex(("127.0.0.1", porta)) == 0
    if ja_aberto:
        print(f"O site já está aberto em {endereco}")
        if abrir_navegador:
            webbrowser.open(endereco)
        return

    os.environ["ESTUDOS_EXEMPLO"] = "1" if exemplo else "0"
    from estudos import criar_app  # só agora, porque criar_app lê a linha de cima

    app = criar_app()
    logging.getLogger("werkzeug").setLevel(logging.ERROR)  # a janela mostra só os erros, não cada clique
    if abrir_navegador:
        threading.Timer(1, webbrowser.open, [endereco]).start()
    print(f"\n  O site está em {endereco}\n  Deixe esta janela aberta enquanto usa. Para fechar o site, feche a janela.\n")
    # 127.0.0.1 = só este computador alcança. O servidor que vem com o Flask basta para uma
    # pessoa neste PC. Para a internet, quem hospeda usa outro.
    app.run(host="127.0.0.1", port=porta)


if __name__ == "__main__":
    main(sys.argv[1:])