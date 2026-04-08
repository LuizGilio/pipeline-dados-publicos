import schedule
import time
from src.extractor import buscar_serie
from src.transformer import transformar
from src.loader import carregar
from src.logger import logger

INDICADORES = {
    "IPCA": 433,
    "Selic": 11,
    "Dolar": 1
}

DATA_INICIO = "01/01/2024"
DATA_FIM = "31/12/2024"

def executar_pipeline():
    logger.info("Pipeline iniciado")

    for nome, codigo in INDICADORES.items():
        logger.info(f"Processando {nome}...")

        dados = buscar_serie(codigo, DATA_INICIO, DATA_FIM)
        df = transformar(dados, nome)
        carregar(df)

    logger.info("Pipeline finalizado")

def agendar():
    schedule.every().day.at("06:00").do(executar_pipeline)
    logger.info("Pipeline agendado para 06:00 diariamente")

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    executar_pipeline()