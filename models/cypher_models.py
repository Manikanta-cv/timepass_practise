from pydantic import BaseModel
from typing import Optional


class SchemaModels(BaseModel):
    schema: bool = False


class FetchModel(BaseModel):
    id: Optional[int] = 0


class FetchResponse(BaseModel):
    response: dict | list


class InsertModel(BaseModel):
    name: str
    age: int
    balance: int | float


class ResponseModel(BaseModel):
    message: str = "Row inserted successfully"
    id: int


class DeleteModel(BaseModel):
    id: int


class DeleteResponse(BaseModel):
    id: int
    message: str = "Row deleted successfully"


class PutModel(BaseModel):
    id: int
    balance: int | float | None = None
    age: int | None = None
