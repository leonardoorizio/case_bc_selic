from pyspark.sql.functions import col, to_date, regexp_replace
from pyspark.sql.types import DecimalType

# 1. Leitura da tabela Bronze
df_bronze = spark.table("bronze_selic")

# 2. Normalização dos tipos
df_silver = (
    df_bronze
    # converte data (string -> date)
    .withColumn("data", to_date(col("data"), "dd/MM/yyyy"))
    
    # converte valor (string -> decimal)
    .withColumn(
        "valor",
        regexp_replace(col("valor"), ",", ".").cast(DecimalType(10, 6))
    )
    
    # mantém apenas colunas relevantes
    .select(
        col("data"),
        col("valor"),
        col("data_extracao")
    )
)

# 3. Grava tabela Silver
(
    df_silver
    .write
    .mode("overwrite")
    .saveAsTable("silver_selic")
)
