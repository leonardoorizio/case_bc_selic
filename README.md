📊 Case Engenharia de Dados – SELIC Pipeline (Databricks)

🇧🇷 Português

Visão Geral

Pipeline de Engenharia de Dados com Databricks, utilizando Medallion Architecture (Bronze, Silver e Gold) para ingestão, tratamento e análise da Taxa SELIC, a partir da API pública do Banco Central do Brasil.

Projeto focado em boas práticas de mercado, organização de código e dados prontos para consumo analítico.

Arquitetura
API BCB → Bronze → Silver → Gold

O que foi feito

Ingestão de dados via API REST

Tratamento e normalização com PySpark

Modelagem analítica mensal e anual

Persistência em Unity Catalog

Camadas

Bronze: dados brutos + metadado de extração

Silver: dados limpos, tipados e normalizados

Gold:

SELIC média mensal (gold_selic_mensal)

SELIC acumulada anual (gold_selic_anual)

Tecnologias

Databricks · Apache Spark · PySpark · Unity Catalog · Python · REST API

🇺🇸 English
Overview

Data Engineering pipeline built in Databricks, following the Medallion Architecture (Bronze, Silver, and Gold) to ingest, process, and analyze SELIC interest rate data from the Central Bank of Brazil public API.

This project focuses on industry best practices, clean architecture, and analytics-ready data.

Architecture
BCB API → Bronze → Silver → Gold

What was implemented

Data ingestion via REST API

Data cleaning and normalization using PySpark

Monthly and yearly analytical modeling

Data persistence using Unity Catalog

Layers

Bronze: raw data + extraction metadata

Silver: cleaned and typed data

Gold:

Monthly average SELIC (gold_selic_mensal)

Annual accumulated SELIC (gold_selic_anual)

Technologies

Databricks · Apache Spark · PySpark · Unity Catalog · Python · REST API

👤 Author

Leonardo Gomes
Data Engineer | Analytics | Databricks | Spark
