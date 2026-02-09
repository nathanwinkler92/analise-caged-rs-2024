import basedosdados as bd
import pandas as pd
import duckdb

# Substitua pelo ID que você criou no Passo 2
PROJECT_ID = "analise-caged-486617"

print("Iniciando extração do CAGED (RS - 2024)...")

# Criamos a query SQL para filtrar os dados antes de baixar
query = """
SELECT 
    ano, mes, sigla_uf, id_municipio, cnae_2_secao, 
    cbo_2002, saldo_movimentacao, idade, grau_instrucao, 
    sexo, raca_cor, salario_mensal, tipo_deficiencia
FROM `basedosdados.br_me_caged.microdados_movimentacao`
WHERE sigla_uf = 'RS' AND ano = 2024
"""

# O comando abaixo vai abrir o navegador para você logar na sua conta Google
df = bd.read_sql(query, billing_project_id=PROJECT_ID)

print(f"Sucesso! {len(df)} linhas extraídas.")

# Criando o banco de dados DuckDB local
con = duckdb.connect('caged_rs.db')
con.execute("CREATE OR REPLACE TABLE movimentacoes AS SELECT * FROM df")

print("Dados salvos no arquivo caged_rs.db!")