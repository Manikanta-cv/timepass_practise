from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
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


class Settings(BaseSettings):
    SECRET_KEY: str
    ALGORITHM: str
    NAME: str
    SECRET_PASSWORD: str
    model_config = SettingsConfigDict(
        env_file=r"C:\Projects\everest\project\.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )
