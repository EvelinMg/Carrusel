#!/usr/bin/env python3
import http.server
import socketserver
import webbrowser
import socket
import os

# Puerto para el servidor
PORT = 8000

# Obtener la IP local de la computadora
def get_local_ip():
    try:
        # Conectar a una dirección externa para obtener la IP local
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

# Cambiar al directorio del proyecto
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Crear el servidor
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    local_ip = get_local_ip()
    
    print("=" * 60)
    print("🚀 SERVIDOR INICIADO")
    print("=" * 60)
    print(f"📱 Para acceder desde tu celular:")
    print(f"   http://{local_ip}:{PORT}")
    print("=" * 60)
    print(f"💻 Para acceder desde tu computadora:")
    print(f"   http://localhost:{PORT}")
    print("=" * 60)
    print("📋 INSTRUCCIONES:")
    print("1. Asegúrate de que tu celular y computadora estén en la misma red WiFi")
    print("2. Abre el navegador en tu celular")
    print(f"3. Ve a: http://{local_ip}:{PORT}")
    print("4. ¡Disfruta tu carrusel móvil!")
    print("=" * 60)
    print("⏹️  Presiona Ctrl+C para detener el servidor")
    print("=" * 60)
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Servidor detenido")
