from pydantic import BaseModel


class SchemaModel(BaseModel):
    schema: bool = False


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
