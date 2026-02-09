# 📊 Análise Estratégica do Mercado de Trabalho - RS 2024 (Base CAGED)

## 🚀 Sobre o Projeto
Este repositório contém um pipeline completo de análise de dados (ETL), focado no diagnóstico do mercado de trabalho do Rio Grande do Sul em 2024. Como **Gerente Comercial**, utilizei microdados do **Novo CAGED** para identificar padrões salariais e tendências de contratação que auxiliem na tomada de decisão estratégica.

O projeto transforma dados brutos em inteligência, respondendo a perguntas como:
* Qual o impacto real da qualificação acadêmica no salário médio?
* Quais os setores que mais valorizam o nível superior na Região Metropolitana?
* Como está o cenário de inclusão de PCDs nas principais cidades gaúchas?

---

## 🛠️ Arquitetura do Pipeline

O projeto foi modularizado em três etapas principais:

1. **Extração (`extrair_caged.py`)**: 
   * Extração de Big Data via API da **Base dos Dados** (Google BigQuery).
   * Armazenamento otimizado em **DuckDB**.

2. **Saneamento (`limpar_caged.py`)**: 
   * Limpeza de dados e tratamento de nulos via **Pandas**.
   * Tradução de variáveis categóricas para análise de negócio.

3. **Análise e Visualização (`analises_caged.py`)**: 
   * Tratamento estatístico de **Outliers** (limpeza de salários inconsistentes).
   * Geração de 6 dashboards estratégicos.
   * Formatação visual seguindo o padrão brasileiro (**R$**, separadores de milhar e decimais).

---

## 📈 Insights Gerados
* **Valorização do Diploma**: Comparativo salarial por setor econômico.
* **Dinâmica Regional**: Porto Alegre vs. Cidades da Região Metropolitana (Cachoeirinha, Canoas, etc.).
* **Equidade e Inclusão**: Gap salarial de gênero e volume de contratações PCD.

---

## ⚙️ Tecnologias
* **Python** (Pandas, Matplotlib)
* **SQL** (DuckDB & BigQuery)
* **Git** (Controle de Versão)
