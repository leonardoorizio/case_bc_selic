from pyspark.sql.functions import (
    year,
    month,
    avg,
    sum as spark_sum
)

# 1. Leitura da camada Silver
df_silver = spark.table("silver_selic")

# 2. Selic média mensal
df_gold_mensal = (
    df_silver
    .withColumn("ano", year("data"))
    .withColumn("mes", month("data"))
    .groupBy("ano", "mes")
    .agg(
        avg("valor").alias("selic_media_mensal")
    )
    .orderBy("ano", "mes")
)

# 3. Selic acumulada por ano
df_gold_anual = (
    df_silver
    .withColumn("ano", year("data"))
    .groupBy("ano")
    .agg(
        spark_sum("valor").alias("selic_acumulada_ano")
    )
    .orderBy("ano")
)

# 4. Grava tabelas Gold

(
    df_gold_mensal
    .write
    .mode("overwrite")
    .saveAsTable("gold_selic_mensal")
)

(
    df_gold_anual
    .write
    .mode("overwrite")
    .saveAsTable("gold_selic_anual")
)
