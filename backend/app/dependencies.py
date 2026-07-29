from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.treasury_repository import TreasuryRepository


def get_repository(db: Session = Depends(get_db)) -> TreasuryRepository:
    return TreasuryRepository(db)
