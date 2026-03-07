import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("PG_HOST", "localhost")
port = os.getenv("PG_PORT", "5432")
db   = os.getenv("PG_DB", "iotdb")
user = os.getenv("PG_USER", "iotuser")
pwd  = os.getenv("PG_PASS", "iotpass")

engine = create_engine(f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}")

with engine.begin() as conn:
  conn.execute(text("CREATE TABLE IF NOT EXISTS temperature_readings (device_id TEXT, temperature DOUBLE PRECISION, timestamp TIMESTAMP);"))

print("Conexão OK e tabela base criada (se não existia).")