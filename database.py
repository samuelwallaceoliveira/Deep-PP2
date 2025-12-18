from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData

engine = create_engine("sqlite:///predicoes.db")
meta = MetaData()

predicoes = Table(
    "predicoes", meta,
    Column("id", Integer, primary_key=True),
    Column("emocao", String),
    Column("arquivo", String)
)

meta.create_all(engine)
