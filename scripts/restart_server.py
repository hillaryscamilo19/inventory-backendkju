"""
Script para reiniciar el servidor automáticamente
"""
import subprocess
import sys
import time
import os
import signal

def find_server_process():
    """Encontrar el proceso del servidor"""
    try:
        if os.name == 'nt':  # Windows
            result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], 
                                  capture_output=True, text=True)
            return "python.exe" in result.stdout
        else:  # Linux/Mac
            result = subprocess.run(['pgrep', '-f', 'run.py'], 
                                  capture_output=True, text=True)
            return bool(result.stdout.strip())
    except:
        return False

def kill_server():
    """Terminar el servidor si está ejecutándose"""
    try:
        if os.name == 'nt':  # Windows
            subprocess.run(['taskkill', '/F', '/IM', 'python.exe'], 
                         capture_output=True)
        else:  # Linux/Mac
            subprocess.run(['pkill', '-f', 'run.py'], 
                         capture_output=True)
        print("🛑 Servidor detenido")
        time.sleep(2)
    except:
        pass

def start_server():
    """Iniciar el servidor"""
    print("🚀 Iniciando servidor...")
    try:
        # Ejecutar en background
        if os.name == 'nt':  # Windows
            subprocess.Popen(['python', 'run.py'], 
                           creationflags=subprocess.CREATE_NEW_CONSOLE)
        else:  # Linux/Mac
            subprocess.Popen(['python', 'run.py'])
        
        print("✅ Servidor iniciado")
        print("🌐 Documentación: http://localhost:8000/docs")
        return True
    except Exception as e:
        print(f"❌ Error iniciando servidor: {e}")
        return False

def main():
    print("🔄 Reiniciando servidor...")
    print("=" * 50)
    
    # Detener servidor si está ejecutándose
    if find_server_process():
        print("🛑 Deteniendo servidor actual...")
        kill_server()
    
    # Iniciar servidor
    if start_server():
        print("\n✅ Servidor reiniciado exitosamente")
        print("\n🧪 Para probar:")
        print("   python scripts/test_login.py")
        
        # Esperar un poco y probar
        print("\n⏳ Esperando que el servidor inicie...")
        time.sleep(5)
        
        # Probar conexión
        try:
            import requests
            response = requests.get("http://localhost:8000/health", timeout=5)
            if response.status_code == 200:
                print("✅ Servidor respondiendo correctamente")
            else:
                print("⚠️  Servidor iniciado pero con problemas")
        except:
            print("⚠️  Servidor iniciando... prueba en unos segundos")
    else:
        print("❌ No se pudo reiniciar el servidor")

if __name__ == "__main__":
    main()
