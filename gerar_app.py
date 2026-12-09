
import os
import webbrowser
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORTA = 8000

def iniciar_servidor():
    servidor = HTTPServer(
        ("127.0.0.1", PORTA),
        SimpleHTTPRequestHandler
    )
    servidor.serve_forever()

if __name__ == "__main__":
    pasta = os.path.dirname(os.path.abspath(__file__))
    os.chdir(pasta)

    thread = threading.Thread(
        target=iniciar_servidor,
        daemon=True
    )
    thread.start()

    print("Vozes que Protegem iniciado!")
    print(f"Acesse: http://localhost:{PORTA}")

    webbrowser.open(f"http://localhost:{PORTA}")

    input("Pressione ENTER para encerrar o aplicativo...")

