from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_
from typing import List, Optional
from datetime import datetime, date

from database import get_db
from models import User, Transaction, Item, Category, StockMovement
from schemas import TransactionReport, StockReport
from routers.auth import get_current_active_user

router = APIRouter()

@router.get("/transactions", response_model=List[TransactionReport])
async def get_transaction_report(
    start_date: Optional[date] = Query(None, description="Fecha inicio (YYYY-MM-DD)"),
    end_date: Optional[date] = Query(None, description="Fecha fin (YYYY-MM-DD)"),
    user_id: Optional[int] = Query(None, description="ID del usuario"),
    area: Optional[str] = Query(None, description="Área del usuario"),
    category_id: Optional[int] = Query(None, description="ID de categoría"),
    transaction_type: Optional[str] = Query(None, description="ENTREGA o DEVOLUCION"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Reporte detallado de transacciones"""
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    query = db.query(
        User.full_name.label("user_name"),
        User.area.label("user_area"),
        Item.name.label("item_name"),
        Category.name.label("category_name"),
        Transaction.quantity,
        Transaction.transaction_type,
        Transaction.transaction_date
    ).join(
        User, Transaction.user_id == User.id
    ).join(
        Item, Transaction.item_id == Item.id
    ).join(
        Category, Item.category_id == Category.id
    )
    
    # Aplicar filtros
    if start_date:
        query = query.filter(func.date(Transaction.transaction_date) >= start_date)
    if end_date:
        query = query.filter(func.date(Transaction.transaction_date) <= end_date)
    if user_id:
        query = query.filter(Transaction.user_id == user_id)
    if area:
        query = query.filter(User.area.ilike(f"%{area}%"))
    if category_id:
        query = query.filter(Item.category_id == category_id)
    if transaction_type:
        query = query.filter(Transaction.transaction_type == transaction_type)
    
    results = query.order_by(Transaction.transaction_date.desc()).all()
    
    return [
        TransactionReport(
            user_name=result.user_name,
            user_area=result.user_area,
            item_name=result.item_name,
            category_name=result.category_name,
            quantity=result.quantity,
            transaction_type=result.transaction_type,
            transaction_date=result.transaction_date
        )
        for result in results
    ]

@router.get("/stock", response_model=List[StockReport])
async def get_stock_report(
    category_id: Optional[int] = Query(None, description="ID de categoría"),
    low_stock_only: bool = Query(False, description="Solo items con stock bajo"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Reporte de estado del inventario"""
    query = db.query(
        Item.name.label("item_name"),
        Category.name.label("category_name"),
        Item.current_stock,
        Item.minimum_stock,
        Item.unit_of_measure
    ).join(
        Category, Item.category_id == Category.id
    ).filter(Item.is_active == True)
    
    if category_id:
        query = query.filter(Item.category_id == category_id)
    
    if low_stock_only:
        query = query.filter(Item.current_stock <= Item.minimum_stock)
    
    results = query.order_by(Category.name, Item.name).all()
    
    return [
        StockReport(
            item_name=result.item_name,
            category_name=result.category_name,
            current_stock=result.current_stock,
            minimum_stock=result.minimum_stock,
            unit_of_measure=result.unit_of_measure,
            needs_restock=result.current_stock <= result.minimum_stock
        )
        for result in results
    ]

@router.get("/dashboard")
async def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Estadísticas para el dashboard"""
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    # Estadísticas generales
    total_users = db.query(User).filter(User.is_active == True).count()
    total_items = db.query(Item).filter(Item.is_active == True).count()
    total_categories = db.query(Category).filter(Category.is_active == True).count()
    
    # Items con stock bajo
    low_stock_items = db.query(Item).filter(
        Item.is_active == True,
        Item.current_stock <= Item.minimum_stock
    ).count()
    
    # Transacciones del mes actual
    current_month = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    monthly_transactions = db.query(Transaction).filter(
        Transaction.transaction_date >= current_month
    ).count()
    
    # Transacciones por tipo este mes
    monthly_entregas = db.query(Transaction).filter(
        Transaction.transaction_date >= current_month,
        Transaction.transaction_type == "ENTREGA"
    ).count()
    
    monthly_devoluciones = db.query(Transaction).filter(
        Transaction.transaction_date >= current_month,
        Transaction.transaction_type == "DEVOLUCION"
    ).count()
    
    # Top 5 items más entregados este mes
    top_items = db.query(
        Item.name,
        func.sum(Transaction.quantity).label("total_quantity")
    ).join(
        Transaction, Item.id == Transaction.item_id
    ).filter(
        Transaction.transaction_date >= current_month,
        Transaction.transaction_type == "ENTREGA"
    ).group_by(Item.id, Item.name).order_by(
        func.sum(Transaction.quantity).desc()
    ).limit(5).all()
    
    # Transacciones por área este mes
    area_stats = db.query(
        User.area,
        func.count(Transaction.id).label("transaction_count")
    ).join(
        Transaction, User.id == Transaction.user_id
    ).filter(
        Transaction.transaction_date >= current_month
    ).group_by(User.area).order_by(
        func.count(Transaction.id).desc()
    ).all()
    
    return {
        "general_stats": {
            "total_users": total_users,
            "total_items": total_items,
            "total_categories": total_categories,
            "low_stock_items": low_stock_items
        },
        "monthly_stats": {
            "total_transactions": monthly_transactions,
            "entregas": monthly_entregas,
            "devoluciones": monthly_devoluciones
        },
        "top_items": [
            {"name": item.name, "quantity": int(item.total_quantity)}
            for item in top_items
        ],
        "area_stats": [
            {"area": stat.area, "transactions": stat.transaction_count}
            for stat in area_stats
        ]
    }
