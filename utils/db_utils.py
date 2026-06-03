from omegaconf import OmegaConf
from pathlib import Path
from sqlalchemy import create_engine, insert, inspect, select  # noqa
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.automap import automap_base
from datetime import datetime

path = Path().parent.resolve() / "configs/config.yml"
config = OmegaConf.load(path)
conn_str = config.postgres.conn_str

engine = create_engine(conn_str, echo=False)
Session = sessionmaker(bind=engine)
Base = automap_base()
Base.prepare(autoload_with=engine)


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
    with Session() as session:
        session.add(res)
        session.commit()
        session.refresh(res)
        print(res.id)


# insert_alchemy("Raju", 30, 34)


def select_user():
    with Session() as session:
        # res = session.query(alchemy.name, alchemy.balance).where(alchemy.id == 6).all()
        res = session.execute(
            select(alchemy.name, alchemy.balance).where(alchemy.id == 6)
        ).all()
        print(res)
        # print(res[0].id, res[0].name, res[0].balance, res[0].age, res[0].is_active)


select_user()
