
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models.book import Book
from schemas.book import BookCreate, BookUpdate
from repositories.book_repo import BookRepo
from repositories.author_repo import AuthorRepo

class BookService():
    def __init__(self):
        self.repo = BookRepo()
        self.author_repo = AuthorRepo()

    def get_all(self, db: Session):
        return self.repo.get_books(db)
    
    def get_by_id(self, db: Session, book_id: int):
        book = self.repo.get_by_id(db, book_id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        return book
    
    def create_book(self, db: Session, data: BookCreate):
        if self.repo.get_book_by_title(db, data.title):
            raise HTTPException(status_code=400, detail="Book already exists")
        
        author = self.author_repo.get_author_by_id(db, data.author_id)
        if not author:
            raise HTTPException(
                status_code=400, detail=f"Author with id={data.author_id} does not exists")
        
        book = Book(**data.model_dump())
        return self.repo.create(db, book)
    
    def update_book(self, db: Session, book_id: int, data: BookUpdate):
        book = self.get_by_id(db, book_id)

        payload = data.model_dump(exclude_unset=True)

        if "author_id" in payload:
            author = self.author_repo.get_author_by_id(db, payload["author_id"])
            if not author:
                raise HTTPException(
                status_code=400, detail=f"Author with id={payload['author_id']} does not exists")

        for field, value in payload.items():
            setattr(book, field, value)

        db.commit()
        db.refresh(book)
        return book
    
    def delete_book(self, db: Session, book_id: int):
        book = self.get_by_id(db, book_id)
        return self.repo.delete(db, book)