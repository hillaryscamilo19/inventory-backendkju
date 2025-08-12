from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from database import get_db
from models import Transaction, Item, User, StockMovement
from schemas import Transaction as TransactionSchema, TransactionCreate
from routers.auth import get_current_active_user

router = APIRouter()

@router.get("/", response_model=List[TransactionSchema])
async def get_transactions(
    skip: int = 0,
    limit: int = 100,
    user_id: int = None,
    item_id: int = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(Transaction)
    
    # Si no es admin, solo puede ver sus propias transacciones
    if not current_user.is_admin:
        query = query.filter(Transaction.user_id == current_user.id)
    else:
        if user_id:
            query = query.filter(Transaction.user_id == user_id)
    
    if item_id:
        query = query.filter(Transaction.item_id == item_id)
    
    transactions = query.order_by(Transaction.created_at.desc()).offset(skip).limit(limit).all()
    return transactions

@router.post("/", response_model=TransactionSchema)
async def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # Verificar que el item existe
    item = db.query(Item).filter(Item.id == transaction.item_id, Item.is_active == True).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Verificar stock disponible para entregas
    if transaction.transaction_type == "ENTREGA":
        if item.current_stock < transaction.quantity:
            raise HTTPException(
                status_code=400, 
                detail=f"Insufficient stock. Available: {item.current_stock}, Requested: {transaction.quantity}"
            )
    
    # Crear la transacción
    db_transaction = Transaction(
        user_id=current_user.id,
        item_id=transaction.item_id,
        quantity=transaction.quantity,
        transaction_type=transaction.transaction_type,
        notes=transaction.notes,
        digital_signature=transaction.digital_signature
    )
    
    db.add(db_transaction)
    db.flush()  # Para obtener el ID de la transacción
    
    # Actualizar stock y crear movimiento
    previous_stock = item.current_stock
    
    if transaction.transaction_type == "ENTREGA":
        item.current_stock -= transaction.quantity
        movement_type = "SALIDA"
    else:  # DEVOLUCION
        item.current_stock += transaction.quantity
        movement_type = "ENTRADA"
    
    # Crear movimiento de stock
    stock_movement = StockMovement(
        item_id=item.id,
        movement_type=movement_type,
        quantity=transaction.quantity,
        previous_stock=previous_stock,
        new_stock=item.current_stock,
        reference_id=db_transaction.id,
        notes=f"Transacción {transaction.transaction_type.lower()}",
        created_by=current_user.id
    )
    
    db.add(stock_movement)
    db.commit()
    db.refresh(db_transaction)
    
    return db_transaction

@router.get("/user/{user_id}", response_model=List[TransactionSchema])
async def get_user_transactions(
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # Solo admin o el mismo usuario pueden ver las transacciones
    if not current_user.is_admin and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    transactions = db.query(Transaction).filter(
        Transaction.user_id == user_id
    ).order_by(Transaction.created_at.desc()).offset(skip).limit(limit).all()
    
    return transactions

@router.get("/{transaction_id}", response_model=TransactionSchema)
async def get_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    
    # Solo admin o el usuario de la transacción pueden verla
    if not current_user.is_admin and transaction.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    return transaction
