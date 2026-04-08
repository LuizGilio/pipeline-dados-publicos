# Pipeline de Dados Públicos

Pipeline ETL automatizado que extrai indicadores econômicos brasileiros da API do Banco Central, transforma com Pandas e armazena em PostgreSQL.

## Indicadores coletados

- IPCA (inflação mensal)
- Selic (taxa básica de juros)
- Dólar (cotação diária)

## Tecnologias

- Python 3
- Pandas
- PostgreSQL + psycopg2
- Requests
- Schedule

## Estrutura

pipeline-dados-publicos/
├── src/
│   ├── extractor.py    # extrai dados da API do Banco 
│   ├── transformer.py  # limpa e transforma com Pandas
│   ├── loader.py       # carrega no PostgreSQL
│   └── logger.py       # sistema de logs
├── main.py             # orquestrador e agendador
├── requirements.txt
└── README.md

## Como rodar

### 1. Clonar e instalar dependências
```bash
git clone https://github.com/LuizGilio/pipeline-dados-publicos
cd pipeline-dados-publicos
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configurar variáveis de ambiente
Cria um arquivo `.env` na raiz:
DATABASE_URL=postgresql://usuario:senha@localhost:5432/pipeline_db

### 3. Criar o banco
```bash
sudo -u postgres psql
```
```sql
CREATE DATABASE pipeline_db;
ALTER TABLE indicadores ADD CONSTRAINT unico_indicador_data UNIQUE (indicador, data);
```

### 4. Executar
```bash
python3 main.py
```

## Estrutura da tabela

| Coluna | Tipo | Descrição |
|---|---|---|
| id | SERIAL | chave primária |
| data | DATE | data do registro |
| valor | NUMERIC | valor do indicador |
| indicador | VARCHAR | nome do indicador |
| criado_em | TIMESTAMP | data de inserção |

## Agendamento

O pipeline roda automaticamente todo dia às 06:00 via biblioteca `schedule`.