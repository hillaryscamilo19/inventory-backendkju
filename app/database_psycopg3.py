from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Configuración de PostgreSQL con psycopg3
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql+psycopg://postgres:12345678@localhost:5432/BDSistema"
)

# Crear el engine con configuración específica para PostgreSQL + psycopg3
try:
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True,  # Verificar conexiones antes de usar
        pool_recycle=300,    # Reciclar conexiones cada 5 minutos
        echo=False           # Cambiar a True para ver las queries SQL
    )
    print("✅ Engine de PostgreSQL (psycopg3) creado exitosamente")
except Exception as e:
    print(f"❌ Error creando engine: {e}")
    raise

# Crear SessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para los modelos
Base = declarative_base()

# Dependency para obtener la sesión de DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Función para verificar la conexión
def check_database_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("✅ Conexión a PostgreSQL (psycopg3) exitosa")
            return True
    except Exception as e:
        print(f"❌ Error conectando a PostgreSQL: {e}")
        print("\n💡 Posibles soluciones:")
        print("   1. Verificar que PostgreSQL esté ejecutándose")
        print("   2. Crear la base de datos 'BDSistema' en pgAdmin")
        print("   3. Verificar credenciales en el archivo .env")
        return False
