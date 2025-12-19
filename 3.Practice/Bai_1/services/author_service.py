from fastapi import HTTPException
from sqlalchemy.orm import Session
from repositories.author_repo import AuthorRepo
from models.author import Author
from schemas.author import AuthorCreate, AuthorUpdate

class AuthorService:
    def __init__(self):
        self.repo = AuthorRepo()

    def get_all(self, db: Session):
        return self.repo.get_authors(db)
    
    def get_by_id(self, db: Session, author_id: int):
        author = self.repo.get_author_by_id(db, author_id)
        if not author:
            raise HTTPException(status_code=404, detail="Author not found")
        return author
    
    def create_author(self, db: Session, data: AuthorCreate):
        if self.repo.get_author_by_email(db, data.email):
            raise HTTPException(status_code=400, detail="Email already exists")

        author = Author(**data.model_dump())
        return self.repo.create_author(db, author)
    
    def update_author(self, db: Session, author_id: int, data: AuthorUpdate):
        author = self.get_by_id(db, author_id)

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(author, field, value)

        db.commit()
        db.refresh(author)
        return author
    
    def delete_author(self, db: Session, author_id: int):
        author = self.get_by_id(db, author_id)
        self.repo.delete_author(db, author)