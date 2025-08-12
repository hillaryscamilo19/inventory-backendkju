"""
Script para verificar la versión de Python y sugerir soluciones
"""
import sys
import subprocess

def check_python_version():
    """Verificar versión de Python"""
    version = sys.version_info
    print(f"🐍 Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 13:
        print("⚠️  Python 3.13+ detectado")
        print("❌ psycopg2-binary no es compatible con Python 3.13")
        print("\n💡 Soluciones disponibles:")
        print("   1. Usar psycopg3 (recomendado)")
        print("   2. Usar SQLite temporalmente")
        print("   3. Downgrade a Python 3.11 o 3.12")
        return False
    elif version.major == 3 and version.minor >= 8:
        print("✅ Versión compatible con psycopg2")
        return True
    else:
        print("❌ Versión de Python muy antigua")
        return False

def install_psycopg3():
    """Instalar psycopg3"""
    try:
        print("📦 Instalando psycopg[binary]...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "psycopg[binary]==3.1.13"])
        print("✅ psycopg3 instalado exitosamente")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error instalando psycopg3")
        return False

def install_sqlite_deps():
    """Instalar dependencias para SQLite"""
    try:
        print("📦 Instalando dependencias para SQLite...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements_sqlite.txt"])
        print("✅ Dependencias SQLite instaladas")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error instalando dependencias SQLite")
        return False

def main():
    print("🔍 Diagnóstico de compatibilidad")
    print("=" * 50)
    
    compatible = check_python_version()
    
    if not compatible:
        print("\n🔧 Aplicando solución automática...")
        
        # Intentar psycopg3 primero
        if install_psycopg3():
            print("\n✅ Solución aplicada: psycopg3")
            print("📝 Actualiza tu .env con:")
            print("DATABASE_URL=postgresql+psycopg://postgres:12345678@localhost:5432/BDSistema")
            print("\n📁 Usa: app/database_psycopg3.py")
        else:
            # Fallback a SQLite
            if install_sqlite_deps():
                print("\n✅ Solución aplicada: SQLite")
                print("📝 Actualiza tu .env con:")
                print("DATABASE_URL=sqlite:///./BDSistema.db")
                print("\n📁 Usa: app/database_sqlite.py")
            else:
                print("\n❌ No se pudo aplicar ninguna solución automática")
    else:
        print("\n✅ Tu versión de Python es compatible")
        print("💡 Puedes usar psycopg2-binary normalmente")

if __name__ == "__main__":
    main()
