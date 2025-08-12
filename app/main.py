from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
import uvicorn
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

from .database import get_db, check_database_connection
from .router import auth, users, inventory, transactions, reports
from .models import Base
from .database import engine

# Verificar conexión a la base de datos al iniciar
if not check_database_connection():
    print("❌ Error: No se pudo conectar a PostgreSQL")
    print("Verifica que:")
    print("1. PostgreSQL esté ejecutándose")
    print("2. La base de datos 'BDSistema' exista")
    print("3. Las credenciales sean correctas")
    exit(1)

# Crear las tablas si no existen
Base.metadata.create_all(bind=engine)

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
        "database": "PostgreSQL - BDSistema",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    try:
        # Verificar conexión a la base de datos
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": "2024-01-01T00:00:00Z"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database connection failed: {str(e)}"
        )

if __name__ == "__main__":
    print("🚀 Iniciando servidor FastAPI...")
    print(f"📊 Base de datos: PostgreSQL - BDSistema")
    print(f"🌐 Documentación: http://localhost:8000/docs")
    
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8000,
        reload=True if os.getenv("ENVIRONMENT") == "development" else False
    )
