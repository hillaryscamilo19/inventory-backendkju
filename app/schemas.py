from pydantic import BaseModel, EmailStr, validator
from datetime import datetime
from typing import Optional, List
from enum import Enum

class TransactionType(str, Enum):
    ENTREGA = "ENTREGA"
    DEVOLUCION = "DEVOLUCION"

class MovementType(str, Enum):
    ENTRADA = "ENTRADA"
    SALIDA = "SALIDA"
    AJUSTE = "AJUSTE"

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    employee_id: str  # Número de empleado de la empresa (ej: "EMP001", "12345", etc.)
    area: str
    position: str

class UserCreate(UserBase):
    password: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "juan.perez@empresa.com",
                "full_name": "Juan Pérez García",
                "employee_id": "EMP001",  # Número de empleado asignado por RRHH
                "area": "Gestión Humana",
                "position": "Analista de Personal",
                "password": "password123"
            }
        }

class UserCreateWithAutoId(BaseModel):
    """Alternativa: Crear usuario sin especificar employee_id (se genera automáticamente)"""
    email: EmailStr
    full_name: str
    area: str
    position: str
    password: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "maria.lopez@empresa.com",
                "full_name": "María López Rodríguez",
                "area": "Contabilidad",
                "position": "Contadora",
                "password": "password123"
            }
        }

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    area: Optional[str] = None
    position: Optional[str] = None
    is_active: Optional[bool] = None

class User(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Category Schemas
class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Item Schemas
class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    code: str
    category_id: int
    unit_of_measure: str
    minimum_stock: int = 0
    unit_price: float = 0.0

class ItemCreate(ItemBase):
    current_stock: int = 0

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    unit_of_measure: Optional[str] = None
    minimum_stock: Optional[int] = None
    unit_price: Optional[float] = None
    is_active: Optional[bool] = None

class Item(ItemBase):
    id: int
    current_stock: int
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]
    category: Category
    
    class Config:
        from_attributes = True

# Transaction Schemas
class TransactionBase(BaseModel):
    item_id: int
    quantity: int
    transaction_type: TransactionType
    notes: Optional[str] = None
    digital_signature: Optional[str] = None

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int
    user_id: int
    transaction_date: datetime
    created_at: datetime
    user: User
    item: Item
    
    class Config:
        from_attributes = True

# Stock Movement Schemas
class StockMovementCreate(BaseModel):
    item_id: int
    movement_type: MovementType
    quantity: int
    notes: Optional[str] = None

class StockMovement(BaseModel):
    id: int
    item_id: int
    movement_type: MovementType
    quantity: int
    previous_stock: int
    new_stock: int
    notes: Optional[str]
    created_at: datetime
    item: Item
    
    class Config:
        from_attributes = True

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# Report Schemas
class TransactionReport(BaseModel):
    user_name: str
    user_area: str
    item_name: str
    category_name: str
    quantity: int
    transaction_type: str
    transaction_date: datetime

class StockReport(BaseModel):
    item_name: str
    category_name: str
    current_stock: int
    minimum_stock: int
    unit_of_measure: str
    needs_restock: bool
