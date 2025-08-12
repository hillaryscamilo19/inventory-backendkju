"""
Script para verificar que todas las dependencias estén instaladas correctamente
"""
import sys

def check_dependencies():
    """Verificar que todas las dependencias estén instaladas"""
    dependencies = [
        ('fastapi', 'FastAPI'),
        ('uvicorn', 'Uvicorn'),
        ('sqlalchemy', 'SQLAlchemy'),
        ('psycopg2', 'PostgreSQL Driver'),
        ('jose', 'JWT'),
        ('passlib', 'Password Hashing'),
        ('dotenv', 'Environment Variables'),
        ('alembic', 'Database Migrations'),
        ('pydantic', 'Data Validation')
    ]
    
    print("🔍 Verificando dependencias...")
    print("=" * 50)
    
    missing_deps = []
    
    for module, name in dependencies:
        try:
            __import__(module)
            print(f"✅ {name:<20} - Instalado")
        except ImportError:
            print(f"❌ {name:<20} - FALTANTE")
            missing_deps.append(module)
    
    print("=" * 50)
    
    if missing_deps:
        print(f"\n❌ Faltan {len(missing_deps)} dependencias:")
        for dep in missing_deps:
            print(f"   - {dep}")
        print("\n💡 Ejecuta: pip install -r requirements.txt")
        return False
    else:
        print("\n🎉 ¡Todas las dependencias están instaladas!")
        return True

def check_database_connection():
    """Verificar conexión a PostgreSQL"""
    try:
        import psycopg2
        from dotenv import load_dotenv
        import os
        
        load_dotenv()
        
        # Intentar conexión
        conn = psycopg2.connect(
            host="localhost",
            database="BDSistema",
            user="postgres",
            password="12345678"
        )
        conn.close()
        print("✅ Conexión a PostgreSQL exitosa")
        return True
        
    except ImportError:
        print("❌ psycopg2 no está instalado")
        return False
    except Exception as e:
        print(f"❌ Error conectando a PostgreSQL: {e}")
        print("\n💡 Verifica que:")
        print("   1. PostgreSQL esté ejecutándose")
        print("   2. La base de datos 'BDSistema' exista")
        print("   3. Las credenciales sean correctas")
        return False

def main():
    """Función principal"""
    print("🚀 Verificación del Sistema")
    print("=" * 50)
    
    # Verificar Python
    print(f"🐍 Python: {sys.version}")
    print()
    
    # Verificar dependencias
    deps_ok = check_dependencies()
    print()
    
    # Verificar base de datos
    if deps_ok:
        print("🔍 Verificando conexión a base de datos...")
        print("=" * 50)
        db_ok = check_database_connection()
        print()
        
        if deps_ok and db_ok:
            print("🎉 ¡Sistema listo para usar!")
            print("\n📋 Próximos pasos:")
            print("   1. python scripts/init_database.py")
            print("   2. python run.py")
        else:
            print("⚠️  Hay problemas que resolver antes de continuar")
    
    input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    main()
