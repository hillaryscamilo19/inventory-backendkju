"""
Script para arreglar completamente el problema de autenticación
"""
import os
import shutil
from datetime import datetime

def backup_current_file():
    """Hacer backup del archivo actual"""
    auth_file = "app/router/auth.py"
    if os.path.exists(auth_file):
        backup_name = f"app/router/auth_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.py"
        shutil.copy2(auth_file, backup_name)
        print(f"✅ Backup creado: {backup_name}")
        return True
    return False

def create_fixed_auth_file():
    """Crear archivo auth.py corregido"""
    auth_content = '''from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
import os

from ..database import get_db
from ..models import User
from ..schemas import Token, LoginRequest, User as UserSchema

router = APIRouter()

# Configuración de seguridad
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/token")

def verify_password(plain_password, hashed_password):
    """Verificar contraseña"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    """Generar hash de contraseña"""
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta = None):
    """Crear token JWT"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def authenticate_user(db: Session, email: str, password: str):
    """Autenticar usuario - FUNCIÓN SÍNCRONA"""
    try:
        # Buscar usuario por email
        user = db.query(User).filter(User.email == email).first()
        if not user:
            print(f"❌ Usuario no encontrado: {email}")
            return False
        
        # Verificar contraseña
        if not verify_password(password, user.hashed_password):
            print(f"❌ Contraseña incorrecta para: {email}")
            return False
        
        # Verificar que esté activo
        if not user.is_active:
            print(f"❌ Usuario inactivo: {email}")
            return False
        
        print(f"✅ Usuario autenticado: {email}")
        return user
        
    except Exception as e:
        print(f"❌ Error en authenticate_user: {e}")
        return False

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """Obtener usuario actual desde token"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: User = Depends(get_current_user)):
    """Obtener usuario activo actual"""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login con OAuth2PasswordRequestForm (para /docs)"""
    print(f"🔐 Intento de login: {form_data.username}")
    
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    print(f"✅ Token generado para: {user.email}")
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
async def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """Login con JSON"""
    print(f"🔐 Intento de login JSON: {login_data.email}")
    
    user = authenticate_user(db, login_data.email, login_data.password)
    if not user:
        print(f"❌ Login fallido para: {login_data.email}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    print(f"✅ Login exitoso para: {user.email}")
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=UserSchema)
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    """Obtener información del usuario actual"""
    return current_user
'''
    
    # Escribir archivo
    with open("app/router/auth.py", "w", encoding="utf-8") as f:
        f.write(auth_content)
    
    print("✅ Archivo auth.py corregido")

def main():
    print("🔧 Aplicando fix completo para autenticación...")
    print("=" * 60)
    
    # Crear directorio scripts si no existe
    if not os.path.exists("scripts"):
        os.makedirs("scripts")
        print("📁 Directorio scripts creado")
    
    # Hacer backup
    print("📁 Creando backup...")
    backup_current_file()
    
    # Crear archivo corregido
    print("🔧 Corrigiendo archivo auth.py...")
    create_fixed_auth_file()
    
    print("\n🎉 Fix completado exitosamente!")
    print("\n📋 Próximos pasos:")
    print("   1. Instalar dependencias: pip install -r requirements.txt")
    print("   2. Inicializar BD: python scripts/init_database.py")
    print("   3. Ejecutar servidor: python run.py")

if __name__ == "__main__":
    main()
