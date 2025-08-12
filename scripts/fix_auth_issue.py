"""
Script para verificar y arreglar el problema de autenticación
"""
import os
import sys

def check_auth_file():
    """Verificar el archivo auth.py"""
    auth_file = "app/router/auth.py"
    
    if not os.path.exists(auth_file):
        print(f"❌ No se encuentra el archivo: {auth_file}")
        return False
    
    print(f"✅ Archivo encontrado: {auth_file}")
    
    # Leer el archivo
    with open(auth_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Verificar si tiene el problema
    if "async def authenticate_user" in content:
        print("❌ Problema encontrado: authenticate_user es async pero no debería serlo")
        return False
    elif "def authenticate_user" in content:
        print("✅ authenticate_user está correctamente definida como función normal")
        return True
    else:
        print("❌ No se encuentra la función authenticate_user")
        return False

def fix_auth_file():
    """Arreglar el archivo auth.py"""
    auth_file = "app/router/auth.py"
    
    try:
        with open(auth_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Reemplazar async def por def
        content = content.replace(
            "async def authenticate_user(db: Session, email: str, password: str):",
            "def authenticate_user(db: Session, email: str, password: str):"
        )
        
        # Escribir el archivo corregido
        with open(auth_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print("✅ Archivo auth.py corregido")
        return True
        
    except Exception as e:
        print(f"❌ Error corrigiendo archivo: {e}")
        return False

def main():
    print("🔧 Verificando problema de autenticación...")
    print("=" * 50)
    
    if check_auth_file():
        print("\n✅ El archivo auth.py está correcto")
    else:
        print("\n🔧 Intentando arreglar el archivo...")
        if fix_auth_file():
            print("✅ Archivo corregido exitosamente")
            print("\n💡 Reinicia el servidor:")
            print("   1. Presiona Ctrl+C para detener el servidor")
            print("   2. Ejecuta: python run.py")
            print("   3. Prueba el login nuevamente")
        else:
            print("❌ No se pudo corregir automáticamente")
    
    print("\n🧪 Para probar el login:")
    print("   python scripts/test_login.py")

if __name__ == "__main__":
    main()
