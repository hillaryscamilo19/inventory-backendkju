"""
Script para probar el login después del fix
"""
import requests
import json

def test_login():
    """Probar el login"""
    base_url = "http://localhost:8000"
    
    print("🧪 Probando login...")
    
    # Datos de login
    login_data = {
        "email": "admin@empresa.com",
        "password": "admin123"
    }
    
    try:
        # Hacer login
        response = requests.post(
            f"{base_url}/api/auth/login",
            json=login_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            token = data.get("access_token")
            print(f"✅ Login exitoso!")
            print(f"🔑 Token: {token[:50]}...")
            
            # Probar crear usuario
            test_create_user(token)
            
        else:
            print(f"❌ Error en login: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor")
        print("💡 Asegúrate de que el servidor esté ejecutándose: python run.py")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

def test_create_user(token):
    """Probar crear usuario con el token"""
    base_url = "http://localhost:8000"
    
    print("\n🧪 Probando crear usuario...")
    
    user_data = {
        "email": "test@empresa.com",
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
            headers=headers
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Usuario creado exitosamente!")
            print(f"👤 Employee ID: {data.get('employee_id')}")
            print(f"📧 Email: {data.get('email')}")
        else:
            print(f"❌ Error creando usuario: {response.text}")
            
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    test_login()
