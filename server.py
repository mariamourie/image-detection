"""
DetectaJá! — Servidor local para a interface web.
Serve os arquivos estáticos e abre o navegador automaticamente.
"""
import http.server
import socketserver
import threading
import webbrowser
import os
import sys
import time

PORT = 8080
HOST = "localhost"
WEB_DIR = os.path.join(os.path.dirname(__file__), "web")

class SilentHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def log_message(self, fmt, *args):
        # Suprime logs do servidor para não poluir o terminal
        pass

    def end_headers(self):
        # Headers necessários para acesso à câmera em localhost
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        super().end_headers()

def open_browser():
    time.sleep(1.2)
    url = f"http://{HOST}:{PORT}"
    print(f"\n  Abrindo navegador em {url}")
    print("  (Se não abrir, copie e cole o endereço no Chrome/Firefox)\n")
    webbrowser.open(url)

def main():
    if not os.path.isdir(WEB_DIR):
        print(f"  ERRO: Pasta 'web/' não encontrada em {WEB_DIR}")
        sys.exit(1)

    print(f"\n  Servidor iniciado em http://{HOST}:{PORT}")
    print("  Pressione CTRL+C para encerrar.\n")

    threading.Thread(target=open_browser, daemon=True).start()

    try:
        with socketserver.TCPServer((HOST, PORT), SilentHandler) as httpd:
            httpd.allow_reuse_address = True
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n  Servidor encerrado.")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"\n  ERRO: Porta {PORT} já está em uso.")
            print(f"  Tente acessar diretamente: http://{HOST}:{PORT}\n")
        else:
            raise

if __name__ == "__main__":
    main()