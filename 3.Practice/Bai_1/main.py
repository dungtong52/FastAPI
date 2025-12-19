from fastapi import FastAPI
from api.v1.author import router as author_router
from api.v1.book import router as book_router
from core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(author_router)
app.include_router(book_router)