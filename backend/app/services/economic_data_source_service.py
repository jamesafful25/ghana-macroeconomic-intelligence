from sqlalchemy.orm import Session

from app.models import EconomicDataSource
from app.schemas.economic_data_source import (
    EconomicDataSourceCreate,
    EconomicDataSourceUpdate
)


# 1. CREATE a data source
def create_data_source( db: Session, source_data: EconomicDataSourceCreate):
    source = EconomicDataSource( **source_data.model_dump())

    db.add(source)
    db.commit()
    db.refresh(source)

    return source


# 2. READ ALL data sources
def get_all_data_sources(db: Session):

    sources = db.query(EconomicDataSource).all()

    return sources


# 3. READ ONE data source
def get_data_source(db: Session, source_id: int):

    source = db.query(EconomicDataSource).filter( EconomicDataSource.id == source_id ).first()

    return source


# 4. UPDATE a data source
def update_data_source( db: Session,source_id: int,source_data: EconomicDataSourceUpdate):

    source = get_data_source(db, source_id)

    if source:
        updated_data = source_data.model_dump()

        for field, value in updated_data.items():
            setattr(source, field, value)

        db.commit()
        db.refresh(source)

    return source


# 5. DELETE a data source
def delete_data_source(db: Session, source_id: int):

    source = get_data_source(db, source_id)

    if source:
        db.delete(source)
        db.commit()

    return source