from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.economic_data_source import (
    EconomicDataSourceCreate,
    EconomicDataSourceUpdate,
    EconomicDataSourceResponse
)
from app.services import economic_data_source_service


router = APIRouter(
    prefix="/data-sources",
    tags=["Economic Data Sources"]
)


# 1. CREATE a data source
@router.post(
    "/",
    response_model=EconomicDataSourceResponse,
    status_code=status.HTTP_201_CREATED
)
def create_data_source(
    source_data: EconomicDataSourceCreate,
    db: Session = Depends(get_db)
):
    source = economic_data_source_service.create_data_source(
        db,
        source_data
    )

    return source


# 2. READ ALL data sources
@router.get(
    "/",
    response_model=list[EconomicDataSourceResponse]
)
def get_all_data_sources(
    db: Session = Depends(get_db)
):
    sources = economic_data_source_service.get_all_data_sources(db)

    return sources


# 3. READ ONE data source
@router.get(
    "/{source_id}",
    response_model=EconomicDataSourceResponse
)
def get_data_source(
    source_id: int,
    db: Session = Depends(get_db)
):
    source = economic_data_source_service.get_data_source(
        db,
        source_id
    )

    if not source:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic data source not found"
        )

    return source


# 4. UPDATE a data source
@router.put(
    "/{source_id}",
    response_model=EconomicDataSourceResponse
)
def update_data_source(
    source_id: int,
    source_data: EconomicDataSourceUpdate,
    db: Session = Depends(get_db)
):
    source = economic_data_source_service.update_data_source(
        db,
        source_id,
        source_data
    )

    if not source:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic data source not found"
        )

    return source


# 5. DELETE a data source
@router.delete(
    "/{source_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_data_source(
    source_id: int,
    db: Session = Depends(get_db)
):
    source = economic_data_source_service.delete_data_source(
        db,
        source_id
    )

    if not source:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Economic data source not found"
        )

    return None