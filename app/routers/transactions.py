from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db
from .auth import get_current_user

from sqlalchemy import func
from decimal import Decimal


router = APIRouter(
    prefix="/transactions",
    tags=["transactions"],
)


@router.post(
    "/", response_model=schemas.TransactionResponse, status_code=status.HTTP_201_CREATED
)
def create_transaction(
    transaction: schemas.TransactionCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    new_transaction = models.Transaction(
        transaction_type=transaction.transaction_type,
        transaction_title=transaction.transaction_title,
        amount=transaction.amount,
        date=transaction.date,
        category=transaction.category,
        description=transaction.description,
        user_id=current_user.id,
    )

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)
    return new_transaction


@router.get("/", response_model=list[schemas.TransactionResponse])
def get_transactions(
    db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)
):
    transactions = (
        db.query(models.Transaction)
        .filter(models.Transaction.user_id == current_user.id)
        .all()
    )
    return transactions


@router.get("/summary")
def get_transaction_summary(
    db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)
):
    results = (
        db.query(
            models.Transaction.transaction_type, func.sum(models.Transaction.amount)
        )
        .filter(models.Transaction.user_id == current_user.id)
        .group_by(models.Transaction.transaction_type)
        .all()
    )
    summary = {
        "total_income": Decimal("0.00"),
        "total_expense": Decimal("0.00"),
        "total_lending": Decimal("0.00"),
        "total_borrow": Decimal("0.00"),
    }

    for transaction_type, total in results:
        if transaction_type.lower() == "income":
            summary["total_income"] = total
        elif transaction_type.lower() == "expense":
            summary["total_expense"] = total
        elif transaction_type.lower() == "lending":
            summary["total_lending"] = total
        elif transaction_type.lower() == "borrow":
            summary["total_borrow"] = total

    summary["current_balance"] = (
        summary["total_income"]
        - summary["total_expense"]
        - summary["total_lending"]
        + summary["total_borrow"]
    )

    return summary
