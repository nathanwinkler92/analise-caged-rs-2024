import duckdb
import pandas as pd

con = duckdb.connect('caged_rs.db')

# Carrega os dados para o Pandas para limpar
df = con.execute("SELECT * FROM movimentacoes").df()

# Exemplo de tradução de códigos (conforme dicionário do CAGED)
dicionario_sexo = {1: 'Masculino', 3: 'Feminino', 9: 'Não Identificado'}
df['sexo_desc'] = df['sexo'].map(dicionario_sexo)

# Limpando salários (remover valores irreais ou nulos)
df = df[df['salario_mensal'] > 0]

# Salva a versão limpa de volta no banco
con.execute("CREATE OR REPLACE TABLE movimentacoes_limpas AS SELECT * FROM df")
print("Dados limpos e prontos para análise!")