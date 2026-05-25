from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:SENHA@localhost:5432/dw_verdanadesk"
)