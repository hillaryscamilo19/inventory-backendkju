"""
Script para ejecutar la aplicación FastAPI
"""
import uvicorn
from app.main import app

if __name__ == "__main__":
    print("🚀 Iniciando servidor FastAPI...")
    print("📊 Base de datos: PostgreSQL - BDSistema")
    print("🌐 Documentación: http://localhost:8000/docs")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
