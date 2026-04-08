import psycopg2
import os
from dotenv import load_dotenv
from src.logger import logger

load_dotenv()

def criar_tabela(conn):
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS indicadores (
                id SERIAL PRIMARY KEY,
                data DATE NOT NULL,
                valor NUMERIC(10, 4) NOT NULL,
                indicador VARCHAR(50) NOT NULL,
                criado_em TIMESTAMP DEFAULT NOW()
            )        
        """)
        conn.commit()
        logger.info("Tabela verificada/criada")

def carregar(df):
    if df.empty:
        logger.warning("DaataFrame vazio - nada para carregar")
        return

    conn = None
    try:
        conn = psycopg2.connect(os.getenv("DATABASE_URL"))
        criar_tabela(conn)

        with conn.cursor() as cur:
            for _, row in df.iterrows():
               cur.execute("""
                    INSERT INTO indicadores (data, valor, indicador)
                    VALUES (%s, %s, %s)
                    ON CONFLICT DO NOTHING
                """, (row["data"].date(), float(row["valor"]), row["indicador"]))

        conn.commit()
        logger.info(f"{len(df)} registros carregados - {df['indicador'].iloc[0]}")

    except Exception as e:
        logger.error (f"Erro ao carregar dados: {e}")
        if conn:
            conn.rollback()

    finally:
        if conn:
            conn.close()                                