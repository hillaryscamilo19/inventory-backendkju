"""
Script para probar el flujo completo: login + crear usuario
"""
import requests
import json
import time

def test_complete_flow():
    """Probar flujo completo"""
    base_url = "http://localhost:8000"
    
    print("🧪 Probando flujo completo...")
    print("=" * 50)
    
    # Paso 1: Verificar que el servidor responde
    print("1️⃣ Verificando servidor...")
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            print("✅ Servidor respondiendo")
        else:
            print(f"⚠️  Servidor responde con código: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Servidor no responde")
        print("💡 Ejecuta: python run.py")
        return False
    except Exception as e:
        print(f"❌ Error conectando: {e}")
        return False
    
    # Paso 2: Probar login
    print("\n2️⃣ Probando login...")
    login_data = {
        "email": "admin@empresa.com",
        "password": "admin123"
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/auth/login",
            json=login_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            token = data.get("access_token")
            print(f"✅ Login exitoso")
            print(f"🔑 Token obtenido: {token[:30]}...")
        else:
            print(f"❌ Login falló: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error en login: {e}")
        return False
    
    # Paso 3: Probar crear usuario
    print("\n3️⃣ Probando crear usuario...")
    user_data = {
        "email": f"test_{int(time.time())}@empresa.com",  # Email único
        "full_name": "Usuario de Prueba",
        "area": "Sistemas",
        "position": "Desarrollador",
        "password": "password123"
    }
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/users/auto",
            json=user_data,
            headers=headers,
            timeout=10
        )
        
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Usuario creado exitosamente")
            print(f"👤 Employee ID: {data.get('employee_id')}")
            print(f"📧 Email: {data.get('email')}")
            print(f"🏢 Área: {data.get('area')}")
        else:
            print(f"❌ Error creando usuario: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error creando usuario: {e}")
        return False
    
    print("\n🎉 ¡Flujo completo exitoso!")
    print("\n💡 Ahora puedes usar la API normalmente:")
    print("   📖 Documentación: http://localhost:8000/docs")
    print("   🔐 Login: POST /api/auth/login")
    print("   👥 Crear usuario: POST /api/users/auto")
    
    return True

if __name__ == "__main__":
    test_complete_flow()
