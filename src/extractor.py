import requests
from src.logger import logger

def buscar_serie(codigo: int, data_inicio: str, data_fim: str) -> list:
    url  = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"

    params = {
        "formato": "json",
        "dataInicial": data_inicio,
        "dataFinal": data_fim
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        dados = response.json()
        logger.info(f"Série {codigo} extraída - {len(dados)} registros")
        return dados
    except requests.exceptions.Timeout:
        logger.error(f"Timeout ao buscar série {codigo}")
        return []
    except requests.exceptions.HTTPError as e:
        logger.error(f"Erro HTTP série {codigo}: {e}")
        return[]
    except Exception as e:
        logger.error(f"Erro inesperado série {codigo}: {e}")
        return[]
