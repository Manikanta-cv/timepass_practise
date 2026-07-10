from typing import Any
from models import InsertModel, DeleteModel, FetchModel, PutModel
from omegaconf import OmegaConf
from pathlib import Path
from sqlalchemy import create_engine, insert, inspect, select, func  # noqa
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.ext.automap import automap_base
from datetime import datetime
from configs import settings

path = Path().parent.resolve() / "configs/config.yml"
config = OmegaConf.load(path)
# conn_str = config.postgres.conn_str

engine = create_engine(
    # conn_str,
    settings.CONN_STR,
    echo=False,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
    pool_timeout=30,
    pool_recycle=3600,
)
# Session1 = sessionmaker(bind=engine)
# SessionLocal = Session(bind=engine)
SessionLocal = sessionmaker(bind=engine)
Base = automap_base()
Base.prepare(autoload_with=engine)


def get_db():
    with SessionLocal() as session:
        try:
            yield session
        except Exception:
            session.rollback()
            raise
        finally:
            session.commit()
            session.close()


def get_table_names():
    tables = inspect(engine).get_table_names()
    print(tables)


# HACK: All the availabe table names in db refreshed on 27-05-2026
# ['checkpoint_migrations', 'checkpoints', 'checkpoint_blobs', 'checkpoint_writes', 'store_migrations', 'store', 'alchemy', 'users', 'ai_chatbot', 'tool_codes']

alchemy = Base.classes.alchemy


def insert_alchemy(name: str, age: int, balance: int):
    res = alchemy(
        name=name, age=age, balance=balance, created_at=datetime.now(), is_active=True
    )
    with SessionLocal() as session:
        session.add(res)
        session.commit()
        # session.refresh(res)
        print(res.id)


# insert_alchemy("Raju", 30, 34)


def select_user():
    with SessionLocal() as session:
        # res = session.query(alchemy.name, alchemy.balance).where(alchemy.id == 6).all()
        res = session.execute(
            select(alchemy.name, alchemy.balance).where(alchemy.id == 6)
        ).all()
        print(res)
        # print(res[0].id, res[0].name, res[0].balance, res[0].age, res[0].is_active)


class DB:
    def __init__(self, db: Session):
        self.db = db

    def fetch(self, model: FetchModel) -> list[Any]:
        if model.id != 0:
            res = self.db.get(alchemy, model.id)
            return [res.__dict__]
        else:
            res = self.db.query(Base.classes.alchemy).all()
            return [i.__dict__ for i in res]

    # name=name, age=age, balance=balance, created_at=datetime.now(), is_active=True
    def iop(self, model: InsertModel):
        add = alchemy(
            name=model.name,
            age=model.age,
            balance=model.balance,
            created_at=func.now(),
            is_active=True,
        )
        self.db.add(add)
        self.db.commit()
        self.db.refresh(add)
        return add.id

    def dop(self, model: DeleteModel):
        # res = self.db.query(alchemy).where(alchemy.id == model.id)
        res = self.db.get(alchemy, model.id)
        if res:
            self.db.delete(res)
            return "Deleted"
        return None

    def put(self, model: PutModel):
        res = self.db.get(alchemy, model.id)
        dump = model.model_dump(exclude_unset=True)
        dump["updated_at"] = func.now()
        for k, v in dump.items():
            setattr(res, k, v)
        self.db.commit()
        self.db.refresh(res)
        return [res.__dict__]


if __name__ == "__main__":
    select_user()
