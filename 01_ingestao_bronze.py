import requests
from datetime import datetime, date
from pyspark.sql.functions import lit

hoje = date.today()
data_inicial = hoje.replace(year=hoje.year - 1).strftime("%d/%m/%Y")

# 1. API
url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados"

params = {
    "formato": "json",
    "dataInicial": data_inicial
}

headers = {
    "Accept": "application/json"
}

response = requests.get(url, params=params, headers=headers)

if response.status_code != 200:
    raise Exception(f"Erro na API BCB: {response.status_code}")

dados = response.json()

# 2. DataFrame Spark
df_bronze = spark.createDataFrame(dados)

# 3. Metadado de extração
data_extracao = datetime.now().strftime("%Y-%m-%d")

df_bronze = df_bronze.withColumn("data_extracao", lit(data_extracao))

# 4. Grava como tabela Bronze (Unity Catalog)
(
    df_bronze
    .write
    .mode("overwrite")
    .saveAsTable("bronze_selic")
)
