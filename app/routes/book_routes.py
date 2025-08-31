from http.client import HTTPException

from fastapi import APIRouter,Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from app.db.database import get_session
from typing import List
from http import HTTPStatus
from app.services.book_service import BookService
from app.schema.book_schema import BookResponseModel,BookCreateModel
book_router = APIRouter(
    prefix="/books",
    tags=["books"]
)

@book_router.get("/",response_model=List[BookResponseModel])
async def get_books(session:AsyncSession = Depends(get_session)):
    books = await BookService(session).get_all_books()
    return books

@book_router.post("/",response_model=BookResponseModel,status_code=HTTPStatus.CREATED)
async def create_book(
        book_create_data: BookCreateModel,
        session:AsyncSession = Depends(get_session)):
    print(book_create_data)
    created_book = await BookService(session).create_book(book_create_data)
    return created_book

@book_router.get("/{book_id}",response_model=BookResponseModel,status_code=HTTPStatus.OK)
async def get_book(id:str, session:AsyncSession = Depends(get_session)):
    book = await BookService(session).get_books_by_id(id=id)
    return book

@book_router.put("/{book_id}",response_model=BookResponseModel,status_code=HTTPStatus.OK)
async def update_book(id:str,update_book_data:BookCreateModel,session:AsyncSession = Depends(get_session)):
    update_book = await BookService(session).update_book(id,update_book_data)
    return update_book

@book_router.delete("/{book_id}",status_code=HTTPStatus.NO_CONTENT)
async def delete_book(id:str,session:AsyncSession = Depends(get_session)):
    is_deleted = await BookService(session).delete_book(id=id)
    if not is_deleted:
        raise HTTPException()
    return is_deleted