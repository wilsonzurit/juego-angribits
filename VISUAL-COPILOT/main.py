import http.server
import socketserver
import webbrowser
import os

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # Mantiene la terminal limpia de peticiones HTTP
        pass

def run_game_server():
    # Nos movemos a la carpeta raíz de este archivo para evitar fallas de rutas
    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    os.chdir(directorio_actual)
    
    with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
        print(f"==================================================")
        print(f"🔬 LABORATORIO LOCAL ACTIVO")
        print(f"🌍 Jugando en: http://localhost:{PORT}/index.html")
        print(f"🛑 Para apagar el servidor: Ctrl + C en la terminal")
        print(f"==================================================")
        
        # Abre el navegador por ti
        webbrowser.open(f"http://localhost:{PORT}/index.html")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Servidor local apagado con éxito.")

if __name__ == "__main__":
    run_game_server()