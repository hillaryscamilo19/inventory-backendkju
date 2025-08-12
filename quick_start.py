"""
Script de inicio rápido para el sistema
"""
import os
import sys
import subprocess

def check_file_exists(filepath):
    """Verificar si un archivo existe"""
    return os.path.exists(filepath)

def run_command(command):
    """Ejecutar comando"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def setup_environment():
    """Configurar entorno"""
    print("🔧 Configurando entorno...")
    
    # Verificar si existe .env
    if not check_file_exists('.env'):
        print("📝 Creando archivo .env...")
        env_content = """# Database Configuration
DATABASE_URL=sqlite:///./BDSistema.db

# Security
SECRET_KEY=tu-clave-secreta-super-segura-para-jwt-tokens-2024
ACCESS_TOKEN_EXPIRE_MINUTES=480

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080

# Environment
ENVIRONMENT=development
DEBUG=True

# Admin User
ADMIN_EMAIL=admin@empresa.com
ADMIN_PASSWORD=admin123
ADMIN_NAME=Administrador Sistema
"""
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Archivo .env creado")
    
    # Verificar estructura de directorios
    directories = ['app', 'scripts', 'app/router']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Directorio {directory} creado")
    
    # Crear archivos __init__.py si no existen
    init_files = ['app/__init__.py', 'app/router/__init__.py']
    for init_file in init_files:
        if not check_file_exists(init_file):
            with open(init_file, 'w') as f:
                f.write("# Archivo para hacer que el directorio sea un paquete Python\n")
            print(f"📄 {init_file} creado")

def install_dependencies():
    """Instalar dependencias básicas"""
    print("📦 Instalando dependencias básicas...")
    
    basic_deps = [
        "fastapi",
        "uvicorn[standard]",
        "sqlalchemy",
        "python-multipart",
        "python-jose[cryptography]",
        "passlib[bcrypt]",
        "python-dotenv",
        "alembic",
        "pydantic[email]"
    ]
    
    for dep in basic_deps:
        print(f"   Instalando {dep}...")
        success, _, stderr = run_command(f"pip install {dep}")
        if not success:
            print(f"   ⚠️  Error con {dep}: {stderr[:100]}...")
    
    print("✅ Dependencias básicas instaladas")

def test_imports():
    """Probar imports básicos"""
    print("🧪 Probando imports...")
    
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import pydantic
        print("✅ Imports básicos funcionan")
        return True
    except ImportError as e:
        print(f"❌ Error en imports: {e}")
        return False

def main():
    print("🚀 Inicio Rápido del Sistema")
    print("=" * 50)
    
    # Configurar entorno
    setup_environment()
    
    # Instalar dependencias
    install_dependencies()
    
    # Probar imports
    if test_imports():
        print("\n🎉 ¡Sistema listo!")
        print("\n📋 Próximos pasos:")
        print("   1. python scripts/init_database.py")
        print("   2. python run.py")
        print("   3. Abrir http://localhost:8000/docs")
        
        # Preguntar si ejecutar automáticamente
        try:
            response = input("\n¿Ejecutar inicialización automáticamente? (s/n): ")
            if response.lower() in ['s', 'si', 'y', 'yes']:
                print("\n🔄 Ejecutando inicialización...")
                success, stdout, stderr = run_command("python scripts/init_database.py")
                if success:
                    print("✅ Base de datos inicializada")
                    print("\n🌐 Iniciando servidor...")
                    print("   Presiona Ctrl+C para detener")
                    os.system("python run.py")
                else:
                    print(f"❌ Error en inicialización: {stderr}")
        except KeyboardInterrupt:
            print("\n👋 ¡Hasta luego!")
    else:
        print("\n❌ Hay problemas con las dependencias")
        print("💡 Ejecuta: python install_psycopg2_fix.py")

if __name__ == "__main__":
    main()
