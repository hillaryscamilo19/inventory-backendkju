"""
Script para debuggear problemas de autenticación
"""
import os
import sys

def check_database():
    """Verificar que la base de datos tenga el usuario admin"""
    try:
        sys.path.append('.')
        from app.database import SessionLocal
        from app.models import User
        
        db = SessionLocal()
        
        # Buscar usuario admin
        admin = db.query(User).filter(User.email == "admin@empresa.com").first()
        
        if admin:
            print("✅ Usuario admin encontrado en BD")
            print(f"   📧 Email: {admin.email}")
            print(f"   👤 Nombre: {admin.full_name}")
            print(f"   🔑 Es admin: {admin.is_admin}")
            print(f"   ✅ Activo: {admin.is_active}")
            print(f"   🔐 Tiene contraseña: {'Sí' if admin.hashed_password else 'No'}")
            return True
        else:
            print("❌ Usuario admin NO encontrado en BD")
            print("💡 Ejecuta: python scripts/init_database.py")
            return False
            
    except Exception as e:
        print(f"❌ Error verificando BD: {e}")
        return False
    finally:
        try:
            db.close()
        except:
            pass

def check_password_hash():
    """Verificar que el hash de contraseña funcione"""
    try:
        sys.path.append('.')
        from app.router.auth import verify_password, get_password_hash
        
        # Probar hash
        password = "admin123"
        hashed = get_password_hash(password)
        
        print(f"✅ Hash generado: {hashed[:50]}...")
        
        # Probar verificación
        if verify_password(password, hashed):
            print("✅ Verificación de contraseña funciona")
            return True
        else:
            print("❌ Verificación de contraseña falla")
            return False
            
    except Exception as e:
        print(f"❌ Error con hash de contraseña: {e}")
        return False

def main():
    print("🔍 Debuggeando autenticación...")
    print("=" * 50)
    
    # Verificar base de datos
    print("1️⃣ Verificando base de datos...")
    db_ok = check_database()
    
    # Verificar hash de contraseña
    print("\n2️⃣ Verificando hash de contraseña...")
    hash_ok = check_password_hash()
    
    print("\n📋 Resumen:")
    print(f"   Base de datos: {'✅' if db_ok else '❌'}")
    print(f"   Hash contraseña: {'✅' if hash_ok else '❌'}")
    
    if not db_ok:
        print("\n💡 Para arreglar BD:")
        print("   python scripts/init_database.py")
    
    if db_ok and hash_ok:
        print("\n✅ Todo parece estar bien")
        print("💡 Prueba el login:")
        print("   python scripts/test_complete_flow.py")

if __name__ == "__main__":
    main()
