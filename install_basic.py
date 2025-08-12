"""
Script simple para instalar dependencias básicas
"""
import subprocess
import sys

def install_package(package):
    """Instalar un paquete"""
    try:
        print(f"📦 Instalando {package}...")
        result = subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} instalado")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Error instalando {package}")
        return False

def main():
    print("🚀 Instalando dependencias básicas...")
    print("=" * 50)
    
    # Lista de dependencias esenciales
    packages = [
        "fastapi==0.104.1",
        "uvicorn[standard]==0.24.0",
        "sqlalchemy==2.0.23", 
        "python-multipart==0.0.6",
        "python-jose[cryptography]==3.3.0",
        "passlib[bcrypt]==1.7.4",
        "python-dotenv==1.0.0",
        "pydantic[email]==2.5.0",
        "requests==2.31.0"
    ]
    
    failed = []
    
    for package in packages:
        if not install_package(package):
            failed.append(package)
    
    if failed:
        print(f"\n❌ Paquetes que fallaron: {len(failed)}")
        for pkg in failed:
            print(f"   - {pkg}")
    else:
        print("\n🎉 ¡Todas las dependencias instaladas!")
    
    print("\n💡 Próximo paso: python fix_app.py")

if __name__ == "__main__":
    main()
