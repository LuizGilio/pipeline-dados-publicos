import pandas as pd
from src.logger import logger

def transformar(dados: list, nome_indicador: str) -> pd.DataFrame:
    if not dados:
        logger.warning(f"Nenhum dado para transformar - {nome_indicador}")
        return pd.DataFrame()

    df = pd.DataFrame(dados)

    df = df.rename(columns={"data": "data", "valor": "valor"})

    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")

    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    df = df.dropna(subset=["valor"])

    df["indicador"] = nome_indicador

    df = df.sort_values("data").reset_index(drop=True) 

    logger.info(f"{nome_indicador} transformado - {len(df)} registro válidos")
    return df   