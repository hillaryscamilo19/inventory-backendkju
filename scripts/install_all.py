"""
Script para instalar todas las dependencias necesarias
"""
import subprocess
import sys
import os

def run_command(command):
    """Ejecutar comando y mostrar resultado"""
    try:
        print(f"🔄 Ejecutando: {command}")
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Éxito: {command}")
            if result.stdout:
                print(f"   {result.stdout.strip()}")
            return True
        else:
            print(f"❌ Error: {command}")
            if result.stderr:
                print(f"   {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f"❌ Excepción: {e}")
        return False

def install_dependencies():
    """Instalar dependencias una por una"""
    dependencies = [
        "fastapi==0.104.1",
        "uvicorn[standard]==0.24.0", 
        "sqlalchemy==2.0.23",
        "python-multipart==0.0.6",
        "python-jose[cryptography]==3.3.0",
        "passlib[bcrypt]==1.7.4",
        "python-dotenv==1.0.0",
        "alembic==1.12.1",
        "pydantic[email]==2.5.0",
        "requests==2.31.0"  # Para los scripts de prueba
    ]
    
    print("📦 Instalando dependencias...")
    print("=" * 50)
    
    failed = []
    
    for dep in dependencies:
        if run_command(f"pip install {dep}"):
            print(f"✅ {dep}")
        else:
            print(f"❌ {dep}")
            failed.append(dep)
        print()
    
    if failed:
        print(f"\n⚠️  Dependencias que fallaron: {len(failed)}")
        for dep in failed:
            print(f"   - {dep}")
        return False
    else:
        print("\n🎉 ¡Todas las dependencias instaladas!")
        return True

def try_psycopg():
    """Intentar instalar psycopg para PostgreSQL"""
    print("\n🐘 Intentando instalar driver PostgreSQL...")
    
    strategies = [
        "psycopg2-binary==2.9.9",
        "psycopg2-binary==2.9.8", 
        "psycopg[binary]==3.1.13"
    ]
    
    for strategy in strategies:
        print(f"🔄 Probando: {strategy}")
        if run_command(f"pip install {strategy}"):
            print(f"✅ PostgreSQL driver instalado: {strategy}")
            return True
        print()
    
    print("⚠️  No se pudo instalar driver PostgreSQL")
    print("💡 Usaremos SQLite como alternativa")
    return False

def create_env_file():
    """Crear archivo .env"""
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
    
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Archivo .env creado")
    else:
        print("✅ Archivo .env ya existe")

def main():
    print("🚀 Instalación completa del sistema")
    print("=" * 50)
    
    # Actualizar pip
    print("🔄 Actualizando pip...")
    run_command("python -m pip install --upgrade pip")
    
    # Instalar dependencias básicas
    if install_dependencies():
        print("✅ Dependencias básicas instaladas")
    else:
        print("❌ Problemas con dependencias básicas")
        return
    
    # Intentar PostgreSQL
    postgres_ok = try_psycopg()
    
    # Crear archivo .env
    create_env_file()
    
    # Crear directorios necesarios
    directories = ['scripts', 'app', 'app/router']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Directorio {directory} creado")
    
    # Crear archivos __init__.py
    init_files = ['app/__init__.py', 'app/router/__init__.py']
    for init_file in init_files:
        if not os.path.exists(init_file):
            with open(init_file, 'w') as f:
                f.write("# Archivo para hacer que el directorio sea un paquete Python\n")
            print(f"📄 {init_file} creado")
    
    print("\n🎉 ¡Instalación completada!")
    print("\n📋 Próximos pasos:")
    print("   1. python scripts/complete_fix.py")
    print("   2. python scripts/init_database.py") 
    print("   3. python run.py")
    
    if not postgres_ok:
        print("\n💡 Nota: Se configuró SQLite en lugar de PostgreSQL")
        print("   Para usar PostgreSQL más tarde, instala psycopg2 manualmente")

if __name__ == "__main__":
    main()
