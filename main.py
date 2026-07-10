# # from langchain_openai import ChatOpenAI, OpenAIEmbeddings  # noqa
# # from langchain_experimental.text_splitter import SemanticChunker
# # from dotenv import load_dotenv
# # import fitz

# # load_dotenv()
# # embedding = OpenAIEmbeddings(model="text-embedding-3-small")

# # splitter = SemanticChunker(
# #     embeddings=embedding,
# #     breakpoint_threshold_type="percentile",
# #     breakpoint_threshold_amount=95,
# # )

# # pdf_path = r"C:\Users\ManikantaKarthikeya\Downloads\4336504296.pdf"

# # doc = fitz.open(pdf_path)
# # text = [i.get_text() for i in doc]
# # text = "\n\n".join(text)
# # docs = splitter.create_documents([text])

# from sqlalchemy import create_engine, inspect
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy.ext.automap import automap_base
# from dotenv import load_dotenv
# import os
# from termcolor import colored

# load_dotenv()

# engine = create_engine(os.getenv("DB_STR"), echo=False)
# Session = sessionmaker(bind=engine)
# Base = automap_base()
# Base.prepare(autoload_with=engine)


# def get_tables():
#     tables = inspect(engine).get_table_names()
#     print(tables)


# # get_tables()


# def get_columns():
#     cols = inspect(engine).get_columns("alchemy")
#     for i in cols:
#         print(
#             "column name: ",
#             colored(i.get("name"), "yellow"),
#             "and type is: ",
#             colored(i.get("type"), "cyan"),
#         )


# get_columns()

from fastapi import FastAPI, Depends, HTTPException, status, UploadFile, File
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from utils import DB, get_db
from models import (
    InsertModel,
    ResponseModel,
    DeleteModel,
    DeleteResponse,
    FetchModel,
    PutModel,
    Settings,
)
from prometheus_fastapi_instrumentator import Instrumentator
from jose import jwt, JWTError  # noqa

settings = Settings()
SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM

app = FastAPI()
Instrumentator().instrument(app).expose(app)
security = HTTPBearer()


async def verify_jwt(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if (
            payload["name"] == settings.NAME
            and payload["password"] == settings.SECRET_PASSWORD  # noqa
        ):
            return payload
    except JWTError:
        raise HTTPException(
            detail="Token is invalid", status_code=status.HTTP_401_UNAUTHORIZED
        )


# @app.get("/get_users/{model}", dependencies=[Depends(verify_jwt)])
@app.get("/get_users/{model}")
async def op(model: int, db=Depends(get_db)):
    obj = DB(db)
    try:
        model = FetchModel(id=model)
        res = obj.fetch(model)
        # return FetchResponse(response=res)
        return res
    except Exception as e:
        raise HTTPException(detail=str(e), status_code=500)


@app.post(
    "/insert_row", response_model=ResponseModel, dependencies=[Depends(verify_jwt)]
)
async def pins(model: InsertModel, db=Depends(get_db)):
    obj = DB(db)
    try:
        res = obj.iop(model=model)
        return ResponseModel(id=res)
    except Exception as e:
        raise HTTPException(detail=str(e), status_code=500)


@app.delete(
    "/delete_row", response_model=DeleteResponse, dependencies=[Depends(verify_jwt)]
)
async def delete(model: DeleteModel, db=Depends(get_db)):
    obj = DB(db)
    try:
        res = obj.dop(model)
        if res:
            return DeleteResponse(id=model.id)
        return DeleteResponse(id=0, message="Record not found on given id")
    except Exception as e:
        raise HTTPException(detail=str(e), status_code=500)


@app.put("/put_rows", dependencies=[Depends(verify_jwt)])
async def puts(model: PutModel, db=Depends(get_db)):
    obj = DB(db)
    try:
        res = obj.put(model)
        return res
    except Exception as e:
        raise HTTPException(detail=str(e), status_code=404)


@app.post("/upload", dependencies=[Depends(verify_jwt)])
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "length": len(contents),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", reload=True, port=8000, host="localhost")
