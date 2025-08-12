"""
Script para instalar psycopg2 con diferentes estrategias
"""
import subprocess
import sys
import os

def run_command(command):
    """Ejecutar comando y capturar resultado"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def install_psycopg2():
    """Intentar instalar psycopg2 con diferentes estrategias"""
    strategies = [
        {
            "name": "psycopg2-binary 2.9.9",
            "command": "pip install psycopg2-binary==2.9.9"
        },
        {
            "name": "psycopg2-binary 2.9.8",
            "command": "pip install psycopg2-binary==2.9.8"
        },
        {
            "name": "psycopg2-binary 2.9.7",
            "command": "pip install psycopg2-binary==2.9.7"
        },
        {
            "name": "psycopg2-binary latest",
            "command": "pip install psycopg2-binary"
        },
        {
            "name": "psycopg2 (compilado)",
            "command": "pip install psycopg2"
        }
    ]
    
    print("🔧 Intentando instalar psycopg2...")
    print("=" * 50)
    
    for strategy in strategies:
        print(f"\n📦 Probando: {strategy['name']}")
        success, stdout, stderr = run_command(strategy['command'])
        
        if success:
            print(f"✅ {strategy['name']} instalado exitosamente!")
            return True
        else:
            print(f"❌ Falló: {strategy['name']}")
            if "Microsoft Visual C++" in stderr:
                print("💡 Necesitas Microsoft Visual C++ Build Tools")
    
    print("\n❌ No se pudo instalar ninguna versión de psycopg2")
    return False

def install_alternative_sqlite():
    """Instalar dependencias para SQLite como alternativa"""
    print("\n🔄 Instalando alternativa SQLite...")
    
    dependencies = [
        "fastapi==0.104.1",
        "uvicorn[standard]==0.24.0",
        "sqlalchemy==2.0.23",
        "python-multipart==0.0.6",
        "python-jose[cryptography]==3.3.0",
        "passlib[bcrypt]==1.7.4",
        "python-dotenv==1.0.0",
        "alembic==1.12.1",
        "pydantic[email]==2.5.0"
    ]
    
    for dep in dependencies:
        print(f"📦 Instalando {dep}...")
        success, _, _ = run_command(f"pip install {dep}")
        if not success:
            print(f"❌ Error instalando {dep}")
            return False
    
    print("✅ Dependencias SQLite instaladas exitosamente!")
    return True

def create_sqlite_config():
    """Crear configuración para SQLite"""
    sqlite_env = """# Configuración SQLite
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
        f.write(sqlite_env)
    
    print("✅ Archivo .env configurado para SQLite")

def main():
    print("🚀 Solucionador de problemas psycopg2")
    print("=" * 50)
    
    # Verificar Python
    print(f"🐍 Python: {sys.version}")
    
    # Intentar instalar psycopg2
    if install_psycopg2():
        print("\n🎉 ¡psycopg2 instalado exitosamente!")
        print("💡 Puedes usar PostgreSQL normalmente")
        
        # Instalar resto de dependencias
        print("\n📦 Instalando resto de dependencias...")
        success, _, _ = run_command("pip install -r requirements.txt")
        if success:
            print("✅ Todas las dependencias instaladas")
        else:
            print("⚠️  Algunas dependencias pueden haber fallado")
    else:
        print("\n🔄 Configurando alternativa SQLite...")
        if install_alternative_sqlite():
            create_sqlite_config()
            print("\n✅ Sistema configurado para SQLite")
            print("💡 Para usar PostgreSQL más tarde, instala psycopg2 manualmente")
        else:
            print("\n❌ No se pudo configurar ninguna alternativa")
            return
    
    print("\n🎯 Próximos pasos:")
    print("   1. python scripts/init_database.py")
    print("   2. python run.py")
    print("   3. Abrir http://localhost:8000/docs")

if __name__ == "__main__":
    main()
