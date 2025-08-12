"""
Script para inicializar la base de datos con datos básicos
"""
import sys
import os

# Agregar el directorio padre al path para poder importar los módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.database import engine, SessionLocal, check_database_connection
from app.models import Base, User, Category, Item
from app.routers.auth import get_password_hash
from dotenv import load_dotenv

load_dotenv()

def create_tables():
    """Crear todas las tablas"""
    print("Creando tablas...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tablas creadas exitosamente")

def create_admin_user(db: Session):
    """Crear usuario administrador inicial"""
    admin_email = os.getenv("ADMIN_EMAIL", "admin@empresa.com")
    admin_password = os.getenv("ADMIN_PASSWORD", "admin123")
    admin_name = os.getenv("ADMIN_NAME", "Administrador Sistema")
    
    # Verificar si ya existe
    existing_admin = db.query(User).filter(User.email == admin_email).first()
    if existing_admin:
        print(f"⚠️  Usuario admin ya existe: {admin_email}")
        return existing_admin
    
    # Crear nuevo admin
    admin_user = User(
        email=admin_email,
        full_name=admin_name,
        employee_id="ADMIN001",
        area="Gestión Humana",
        position="Administrador Sistema",
        is_active=True,
        is_admin=True,
        hashed_password=get_password_hash(admin_password)
    )
    
    db.add(admin_user)
    db.commit()
    db.refresh(admin_user)
    
    print(f"✅ Usuario admin creado: {admin_email}")
    print(f"   Contraseña: {admin_password}")
    return admin_user

def create_initial_categories(db: Session):
    """Crear categorías iniciales"""
    categories_data = [
        {
            "name": "Uniformes",
            "description": "Uniformes de trabajo para empleados"
        },
        {
            "name": "Medicamentos",
            "description": "Medicamentos del botiquín institucional"
        },
        {
            "name": "EPP",
            "description": "Elementos de Protección Personal"
        }
    ]
    
    created_categories = []
    for cat_data in categories_data:
        # Verificar si ya existe
        existing_cat = db.query(Category).filter(Category.name == cat_data["name"]).first()
        if existing_cat:
            print(f"⚠️  Categoría ya existe: {cat_data['name']}")
            created_categories.append(existing_cat)
            continue
        
        # Crear nueva categoría
        category = Category(**cat_data)
        db.add(category)
        created_categories.append(category)
        print(f"✅ Categoría creada: {cat_data['name']}")
    
    db.commit()
    return created_categories

def create_sample_items(db: Session, categories):
    """Crear items de ejemplo"""
    # Buscar categorías
    uniformes_cat = next((c for c in categories if c.name == "Uniformes"), None)
    medicamentos_cat = next((c for c in categories if c.name == "Medicamentos"), None)
    epp_cat = next((c for c in categories if c.name == "EPP"), None)
    
    items_data = []
    
    if uniformes_cat:
        items_data.extend([
            {
                "name": "Camisa Polo Azul",
                "description": "Camisa polo azul marino talla M",
                "code": "UNI-POLO-M",
                "category_id": uniformes_cat.id,
                "unit_of_measure": "unidad",
                "minimum_stock": 10,
                "current_stock": 50,
                "unit_price": 25000.0
            },
            {
                "name": "Pantalón Jean",
                "description": "Pantalón jean azul talla 32",
                "code": "UNI-JEAN-32",
                "category_id": uniformes_cat.id,
                "unit_of_measure": "unidad",
                "minimum_stock": 5,
                "current_stock": 25,
                "unit_price": 45000.0
            }
        ])
    
    if medicamentos_cat:
        items_data.extend([
            {
                "name": "Acetaminofén 500mg",
                "description": "Acetaminofén tabletas 500mg",
                "code": "MED-ACET-500",
                "category_id": medicamentos_cat.id,
                "unit_of_measure": "tableta",
                "minimum_stock": 50,
                "current_stock": 200,
                "unit_price": 150.0
            },
            {
                "name": "Alcohol Antiséptico",
                "description": "Alcohol antiséptico 70% - 250ml",
                "code": "MED-ALC-250",
                "category_id": medicamentos_cat.id,
                "unit_of_measure": "frasco",
                "minimum_stock": 10,
                "current_stock": 30,
                "unit_price": 3500.0
            }
        ])
    
    if epp_cat:
        items_data.extend([
            {
                "name": "Guantes de Nitrilo",
                "description": "Guantes de nitrilo desechables talla M",
                "code": "EPP-GUAN-M",
                "category_id": epp_cat.id,
                "unit_of_measure": "par",
                "minimum_stock": 100,
                "current_stock": 500,
                "unit_price": 800.0
            }
        ])
    
    created_items = []
    for item_data in items_data:
        # Verificar si ya existe
        existing_item = db.query(Item).filter(Item.code == item_data["code"]).first()
        if existing_item:
            print(f"⚠️  Item ya existe: {item_data['name']}")
            continue
        
        # Crear nuevo item
        item = Item(**item_data)
        db.add(item)
        created_items.append(item)
        print(f"✅ Item creado: {item_data['name']}")
    
    db.commit()
    return created_items

def main():
    """Función principal"""
    print("🚀 Inicializando base de datos...")
    
    # Verificar conexión
    if not check_database_connection():
        print("❌ No se pudo conectar a la base de datos")
        return
    
    # Crear sesión
    db = SessionLocal()
    
    try:
        # Crear tablas
        create_tables()
        
        # Crear usuario admin
        admin_user = create_admin_user(db)
        
        # Crear categorías iniciales
        categories = create_initial_categories(db)
        
        # Crear items de ejemplo
        items = create_sample_items(db, categories)
        
        print("\n🎉 Base de datos inicializada correctamente!")
        print(f"📊 Resumen:")
        print(f"   - Usuario admin: {admin_user.email}")
        print(f"   - Categorías: {len(categories)}")
        print(f"   - Items: {len(items)}")
        
    except Exception as e:
        print(f"❌ Error inicializando base de datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()
