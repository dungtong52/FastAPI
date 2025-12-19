from sqlalchemy.orm import Session
from models.book import Book

class BookRepo:
    def get_books(self, db: Session):
        return db.query(Book).all()
    
    def get_by_id(self, db: Session, book_id: int):
        return db.query(Book).filter(Book.id == book_id).first()
    
    def create(self, db: Session, book: Book):
        db.add(book)
        db.commit()
        db.refresh(book)
        return book
    
    def delete(self, db: Session, book: Book):
        db.delete(book)
        db.commit(book)

    def get_book_by_title(self, db: Session, title: str):
        return db.query(Book).filter(Book.title == title).first()