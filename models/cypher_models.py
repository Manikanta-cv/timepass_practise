from pydantic import BaseModel


class SchemaModel(BaseModel):
    schema: bool = False
