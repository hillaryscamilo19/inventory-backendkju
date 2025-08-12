"""
Script simple para probar el sistema
"""
def test_imports():
    """Probar que se pueden importar los módulos básicos"""
    try:
        import fastapi
        print("✅ FastAPI")
        
        import uvicorn
        print("✅ Uvicorn")
        
        import sqlalchemy
        print("✅ SQLAlchemy")
        
        import requests
        print("✅ Requests")
        
        print("\n🎉 ¡Todos los módulos disponibles!")
        return True
        
    except ImportError as e:
        print(f"❌ Error importando: {e}")
        return False

def test_login():
    """Probar login básico"""
    try:
        import requests
        
        print("\n🧪 Probando login...")
        
        response = requests.post(
            "http://localhost:8000/api/auth/login",
            json={
                "email": "admin@empresa.com",
                "password": "admin123"
            },
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Login exitoso")
            print(f"🔑 Token: {data.get('access_token', '')[:30]}...")
            return True
        else:
            print(f"❌ Login falló: {response.status_code}")
            print(f"   {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Servidor no responde")
        print("💡 Ejecuta: python run.py")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("🧪 Probando sistema...")
    print("=" * 50)
    
    # Probar imports
    if not test_imports():
        print("\n💡 Ejecuta: python install_basic.py")
        return
    
    # Probar login
    test_login()

if __name__ == "__main__":
    main()
