import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("PG_HOST", "localhost")
port = os.getenv("PG_PORT", "5432")
db   = os.getenv("PG_DB", "iotdb")
user = os.getenv("PG_USER", "iotuser")
pwd  = os.getenv("PG_PASS", "iotpass")

CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "IOT-temp.csv")

engine = create_engine(f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}")

def criar_tabela():
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS temperature_readings (
                device_id TEXT,
                temperature DOUBLE PRECISION,
                timestamp TIMESTAMP
            );
            TRUNCATE TABLE temperature_readings;
        """))
    print("Tabela criada (se não existia).")
    
def carregar_dados():
    df = pd.read_csv(CSV_PATH)
    print("Colunas do CSV:", df.columns.tolist())
    df = df.rename(columns={
        "id": "device_id",
        "temp": "temperature",
        "noted_date": "timestamp"
    })
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors='coerce')
    df = df.dropna(subset=["timestamp"])
    
    
    # colunas importantes
    df = df[["device_id", "temperature", "timestamp"]]
    
    return df

def inserir_dados(df):
    
    df.to_sql("temperature_readings", engine, if_exists="append", index=False)
    print(f"{len(df)} registros inseridos.")


if __name__ == "__main__":
    print("Criando tabela...")
    criar_tabela()
    print("Carregando dados...")
    df = carregar_dados()
    print("Inserindo dados...")
    inserir_dados(df)