from datetime import datetime
from sqlmodel import SQLModel,Field,Column
import sqlalchemy.dialects.postgresql as pgsql
from uuid import UUID,uuid4


class Book(SQLModel,table=True):
    __tablename__ = 'books'
    id:UUID = Field(sa_column=Column(pgsql.UUID, primary_key=True,unique=True, default=uuid4))
    title: str
    author:str
    isbn:str
    description:str
    created_at:datetime = Field(sa_column=Column(pgsql.TIMESTAMP,default=datetime.now))
    updated_at:datetime = Field(sa_column=Column(pgsql.TIMESTAMP,default=datetime.now))
