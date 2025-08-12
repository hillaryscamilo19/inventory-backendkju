from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Configuración de SQLite (alternativa temporal)
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "sqlite:///./BDSistema.db"
)

# Crear el engine con configuración específica para SQLite
try:
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},  # Solo para SQLite
        echo=False           # Cambiar a True para ver las queries SQL
    )
    print("✅ Engine de SQLite creado exitosamente")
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
            print("✅ Conexión a SQLite exitosa")
            return True
    except Exception as e:
        print(f"❌ Error conectando a SQLite: {e}")
        return False
