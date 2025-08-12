"""
Script para arreglar la aplicación completamente
"""
import os

def create_simple_main():
    """Crear un main.py simplificado que funcione"""
    main_content = '''from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

from app.database import get_db, check_database_connection
from app.router import auth, users, inventory, transactions, reports
from app.models import Base
from app.database import engine

app = FastAPI(
    title="Sistema de Control de Medicamentos y Uniformes",
    description="API para gestión de inventario de medicamentos y uniformes - Gestión Humana",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Crear las tablas al iniciar
@app.on_event("startup")
def startup_event():
    print("🚀 Iniciando aplicación...")
    
    # Verificar conexión a la base de datos
    if check_database_connection():
        print("✅ Conexión a base de datos exitosa")
        # Crear las tablas si no existen
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas de base de datos verificadas")
    else:
        print("⚠️  Problemas con la base de datos, pero continuando...")

# Incluir routers
app.include_router(auth.router, prefix="/api/auth", tags=["🔐 Autenticación"])
app.include_router(users.router, prefix="/api/users", tags=["👥 Usuarios"])
app.include_router(inventory.router, prefix="/api/inventory", tags=["📦 Inventario"])
app.include_router(transactions.router, prefix="/api/transactions", tags=["📋 Transacciones"])
app.include_router(reports.router, prefix="/api/reports", tags=["📊 Reportes"])

@app.get("/")
async def root():
    return {
        "message": "Sistema de Control de Medicamentos y Uniformes",
        "version": "1.0.0",
        "status": "🟢 Activo",
        "database": "SQLite - BDSistema.db",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    try:
        # Verificar conexión a la base de datos
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database connection failed: {str(e)}"
        )
'''
    
    with open("app/main.py", "w", encoding="utf-8") as f:
        f.write(main_content)
    print("✅ app/main.py corregido")

def create_simple_run():
    """Crear un run.py simplificado"""
    run_content = '''"""
Script para ejecutar la aplicación FastAPI
"""
import uvicorn

if __name__ == "__main__":
    print("🚀 Iniciando servidor FastAPI...")
    print("📊 Base de datos: SQLite - BDSistema.db")
    print("🌐 Documentación: http://localhost:8000/docs")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
'''
    
    with open("run.py", "w", encoding="utf-8") as f:
        f.write(run_content)
    print("✅ run.py corregido")

def create_env_file():
    """Crear archivo .env simplificado"""
    env_content = '''# Database Configuration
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
'''
    
    with open(".env", "w", encoding="utf-8") as f:
        f.write(env_content)
    print("✅ .env creado")

def create_simple_init_db():
    """Crear script simple para inicializar BD"""
    init_content = '''"""
Script simple para inicializar la base de datos
"""
import sys
import os

# Agregar el directorio actual al path
sys.path.append('.')

try:
    from sqlalchemy.orm import Session
    from app.database import engine, SessionLocal
    from app.models import Base, User
    from app.router.auth import get_password_hash
    from dotenv import load_dotenv
    
    load_dotenv()
    
    def create_tables():
        """Crear todas las tablas"""
        print("📊 Creando tablas...")
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas creadas")
    
    def create_admin_user():
        """Crear usuario administrador"""
        db = SessionLocal()
        
        try:
            # Verificar si ya existe
            existing_admin = db.query(User).filter(User.email == "admin@empresa.com").first()
            if existing_admin:
                print("⚠️  Usuario admin ya existe")
                return
            
            # Crear nuevo admin
            admin_user = User(
                email="admin@empresa.com",
                full_name="Administrador Sistema",
                employee_id="ADMIN001",
                area="Gestión Humana",
                position="Administrador Sistema",
                is_active=True,
                is_admin=True,
                hashed_password=get_password_hash("admin123")
            )
            
            db.add(admin_user)
            db.commit()
            
            print("✅ Usuario admin creado")
            print("   📧 Email: admin@empresa.com")
            print("   🔐 Password: admin123")
            
        except Exception as e:
            print(f"❌ Error creando admin: {e}")
            db.rollback()
        finally:
            db.close()
    
    def main():
        print("🚀 Inicializando base de datos...")
        print("=" * 50)
        
        create_tables()
        create_admin_user()
        
        print("\\n🎉 ¡Base de datos inicializada!")
        print("\\n💡 Próximo paso: python run.py")
    
    if __name__ == "__main__":
        main()

except ImportError as e:
    print(f"❌ Error importando módulos: {e}")
    print("💡 Ejecuta primero: python install_basic.py")
'''
    
    if not os.path.exists("scripts"):
        os.makedirs("scripts")
    
    with open("scripts/init_database.py", "w", encoding="utf-8") as f:
        f.write(init_content)
    print("✅ scripts/init_database.py creado")

def main():
    print("🔧 Arreglando aplicación...")
    print("=" * 50)
    
    # Crear directorios necesarios
    directories = ['app', 'app/router', 'scripts']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 {directory} creado")
    
    # Crear archivos __init__.py
    init_files = ['app/__init__.py', 'app/router/__init__.py']
    for init_file in init_files:
        if not os.path.exists(init_file):
            with open(init_file, 'w') as f:
                f.write("# Paquete Python\n")
            print(f"📄 {init_file} creado")
    
    # Crear archivos principales
    create_simple_main()
    create_simple_run()
    create_env_file()
    create_simple_init_db()
    
    print("\n🎉 ¡Aplicación arreglada!")
    print("\n📋 Próximos pasos:")
    print("   1. python scripts/init_database.py")
    print("   2. python run.py")
    print("   3. Abrir http://localhost:8000/docs")

if __name__ == "__main__":
    main()
