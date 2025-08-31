from http.client import HTTPException
from http import HTTPStatus
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import Sequence
from app.models.models import  Book
from app.schema.book_schema import BookCreateModel, BookResponseModel
from sqlalchemy.exc import IntegrityError



class BookService:
    def __init__(self, session:AsyncSession):
        self.session = session

    async def get_all_books(self)->Sequence[Book]:
        statement = select(Book).order_by(Book.created_at.desc())
        result = await self.session.exec(statement)
        return result.all()

    async def create_book(self,data:BookCreateModel):
        new_book = Book(**data.model_dump())
        self.session.add(new_book)
        try:
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
            raise
        await self.session.refresh(new_book)
        return new_book

    async def get_books_by_id(self,id:str)->BookResponseModel:
        statement = select(Book).where(Book.id == id)
        result = await self.session.exec(statement)
        return result.first()

    async def update_book(self, id:str, update_book_data:BookCreateModel)->BookResponseModel:
        statement = select(Book).where(Book.id == id)
        result = await self.session.exec(statement)
        book = result.first()
        if book is None:
            raise HTTPException()
        for key,value in update_book_data.model_dump().items():
            setattr(book, key, value)

        try:
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
            raise
        await self.session.refresh(book)
        return book

    async def delete_book(self,id:str)->bool:
        statement = select(Book).where(Book.id == id)
        result = await self.session.exec(statement)
        book = result.first()
        if book is None:
            raise HTTPException()
        try:
            await self.session.delete(book)
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
        return True

