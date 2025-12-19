from sqlalchemy.orm import Session
from models.author import Author

class AuthorRepo:
    def get_authors(self, db: Session):
        return db.query(Author).all()

    def get_author_by_id(self, db: Session, author_id: int):
        return db.query(Author).filter(Author.id == author_id).first()

    def get_author_by_email(self, db: Session, email: str):
        return db.query(Author).filter(Author.email == email).first()

    def create_author(self, db: Session, author: Author):
        db.add(author)
        db.commit()
        db.refresh(author)
        return author

    def delete_author(self, db: Session, author: Author):
        db.delete(author)
        db.commit()