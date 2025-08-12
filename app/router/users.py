from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import uuid

from ..database import get_db
from ..models import User
from ..schemas import User as UserSchema, UserCreate, UserCreateWithAutoId, UserUpdate
from .auth import get_current_active_user, get_password_hash

router = APIRouter()

def generate_employee_id(db: Session, area: str) -> str:
    """Generar employee_id automáticamente basado en el área"""
    # Mapeo de áreas a prefijos
    area_prefixes = {
        "gestión humana": "GH",
        "gestion humana": "GH",
        "contabilidad": "CT",
        "sistemas": "SI",
        "administración": "AD",
        "administracion": "AD",
        "ventas": "VT",
        "producción": "PR",
        "produccion": "PR",
        "logística": "LG",
        "logistica": "LG",
        "marketing": "MK",
        "finanzas": "FN"
    }
    
    # Obtener prefijo del área
    area_lower = area.lower()
    prefix = area_prefixes.get(area_lower, "EMP")
    
    # Contar usuarios existentes con el mismo prefijo
    existing_count = db.query(User).filter(
        User.employee_id.like(f"{prefix}%")
    ).count()
    
    # Generar nuevo ID
    new_number = existing_count + 1
    return f"{prefix}{new_number:03d}"  # Ejemplo: GH001, CT002, etc.

@router.get("/", response_model=List[UserSchema])
async def get_users(
    skip: int = 0,
    limit: int = 100,
    area: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Obtener lista de usuarios (solo admins)"""
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    query = db.query(User).filter(User.is_active == True)
    if area:
        query = query.filter(User.area.ilike(f"%{area}%"))
    
    users = query.offset(skip).limit(limit).all()
    return users

@router.post("/", response_model=UserSchema)
async def create_user(
    user: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Crear nuevo usuario con employee_id manual (solo admins)"""
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    # Verificar que el email no exista
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Verificar que el employee_id no exista
    existing_employee = db.query(User).filter(User.employee_id == user.employee_id).first()
    if existing_employee:
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    
    # Crear usuario
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        full_name=user.full_name,
        employee_id=user.employee_id,
        area=user.area,
        position=user.position,
        hashed_password=hashed_password
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.post("/auto", response_model=UserSchema)
async def create_user_auto_id(
    user: UserCreateWithAutoId,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Crear nuevo usuario con employee_id automático (solo admins)"""
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    # Verificar que el email no exista
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Generar employee_id automáticamente
    employee_id = generate_employee_id(db, user.area)
    
    # Crear usuario
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        full_name=user.full_name,
        employee_id=employee_id,
        area=user.area,
        position=user.position,
        hashed_password=hashed_password
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.get("/{user_id}", response_model=UserSchema)
async def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Obtener usuario por ID"""
    # Solo admin o el mismo usuario pueden ver los detalles
    if not current_user.is_admin and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    user = db.query(User).filter(User.id == user_id, User.is_active == True).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user

@router.put("/{user_id}", response_model=UserSchema)
async def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Actualizar usuario"""
    # Solo admin puede actualizar usuarios
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Actualizar campos
    update_data = user_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.get("/areas/list")
async def get_areas(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Obtener lista de áreas disponibles"""
    areas = db.query(User.area).filter(User.is_active == True).distinct().all()
    return [area[0] for area in areas if area[0]]

@router.get("/employee-id/next/{area}")
async def get_next_employee_id(
    area: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Obtener el próximo employee_id disponible para un área"""
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    next_id = generate_employee_id(db, area)
    return {"next_employee_id": next_id, "area": area}
