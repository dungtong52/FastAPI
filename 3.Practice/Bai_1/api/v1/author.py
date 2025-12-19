from fastapi import APIRouter, Depends
from schemas.author import AuthorCreate, AuthorResponse
from services.author_service import AuthorService
from sqlalchemy.orm import Session
from dependencies.db import get_db


router = APIRouter(prefix="/authors", tags=["Authors"])
service = AuthorService()

@router.get("/", response_model=list[AuthorResponse])
def get_authors(db: Session = Depends(get_db)):
    return service.get_all(db)

@router.get("/{author_id}", response_model=AuthorResponse)
def get_author_by_id(author_id: int, db: Session = Depends(get_db)):
    return service.get_by_id(db, author_id)

@router.post("/", response_model=AuthorResponse, status_code=201)
def create_author(data: AuthorCreate, db: Session = Depends(get_db)):
    return service.create_author(db, data)

@router.put("/{author_id}", response_model=AuthorResponse)
def update_author(author_id: int, data: AuthorCreate, db: Session = Depends(get_db)):
    return service.update_author(db, author_id, data)

@router.delete("/{author_id}", status_code=204)
def delete_author(author_id: int, db: Session = Depends(get_db)):
    service.delete_author(db, author_id)