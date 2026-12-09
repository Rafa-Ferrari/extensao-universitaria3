
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORTA = 8000

servidor = HTTPServer(("0.0.0.0", PORTA), SimpleHTTPRequestHandler)

print(f"Servidor iniciado!")
print(f"Acesse: http://localhost:{PORTA}")

try:
    servidor.serve_forever()
except KeyboardInterrupt:
    print("\nServidor encerrado.")
    servidor.server_close()
