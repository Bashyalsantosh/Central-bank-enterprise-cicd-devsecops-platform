
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.transaction import Transaction
from app.schemas.transaction import (
    TransactionCreate,
    TransactionResponse,
)


router = APIRouter(
    prefix="/api/v1/transactions",
    tags=["Banking Transactions"],
)


@router.post(
    "",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_transaction(
    payload: TransactionCreate,
    db: Session = Depends(get_db),
):
    transaction = Transaction(
        source_account=payload.source_account,
        destination_account=payload.destination_account,
        amount=payload.amount,
        currency=payload.currency,
        status="RECEIVED",
    )

    try:
        db.add(transaction)
        db.commit()
        db.refresh(transaction)
        return transaction

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=503,
            detail="Transaction service temporarily unavailable",
        )


@router.get(
    "",
    response_model=list[TransactionResponse],
)
def get_transactions(
    db: Session = Depends(get_db),
):
    try:
        statement = (
            select(Transaction)
            .order_by(Transaction.created_at.desc())
            .limit(100)
        )

        return db.scalars(statement).all()

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Transaction service temporarily unavailable",
        )
