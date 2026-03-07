import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

PG_HOST = os.getenv("PG_HOST", "localhost")
PG_PORT = os.getenv("PG_PORT", "5432")
PG_DB   = os.getenv("PG_DB", "iotdb")
PG_USER = os.getenv("PG_USER", "iotuser")
PG_PASS = os.getenv("PG_PASS", "iotpass")

engine = create_engine(f"postgresql+psycopg2://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}")

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
VIEWS_SQL_PATH = os.path.join(BASE_DIR, "sql", "views.sql")

def criar_views():
    with open(VIEWS_SQL_PATH, "r", encoding="utf-8") as f:
        sql_script = f.read()

    with engine.begin() as conn:
        conn.execute(text(sql_script))

    print("Views criadas com sucesso!")


if __name__ == "__main__":
    criar_views()