import pandas as pd
import duckdb
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import os

# --- 1. CONFIGURAÇÕES ---
DB_NAME = 'caged_rs.db'

def formatar_br(valor, eh_dinheiro=True):
    """Formata para o padrão brasileiro: R$ 3.542,87 ou 1.250"""
    if eh_dinheiro:
        # Padrão R$ 1.234,56
        texto = f"R$ {valor:,.2f}"
        return texto.replace(",", "X").replace(".", ",").replace("X", ".")
    else:
        # Padrão 1.234 (sem decimais para volumes)
        return f"{int(valor):,d}".replace(",", ".")

def preparar_view_analitica():
    con = duckdb.connect(DB_NAME)
    # View tratada (Outliers removidos)
    con.execute("""
        CREATE OR REPLACE VIEW v_master AS 
        SELECT * FROM movimentacoes_limpas 
        WHERE salario_mensal < (SELECT quantile_cont(salario_mensal, 0.99) FROM movimentacoes_limpas)
        AND salario_mensal > 1320
    """)
    con.close()

def executar_pipeline_completo():
    con = duckdb.connect(DB_NAME)
    print("--- 🚀 Iniciando Geração de Gráficos Profissionais ---")

    # 1. ESCOLARIDADE (Salário)
    df_edu = con.execute("""
        SELECT CASE 
            WHEN CAST(grau_instrucao AS INT) <= 4 THEN '1. Fundamental'
            WHEN CAST(grau_instrucao AS INT) IN (5, 6) THEN '2. Médio'
            WHEN CAST(grau_instrucao AS INT) = 7 THEN '3. Sup. Incom.'
            WHEN CAST(grau_instrucao AS INT) = 8 THEN '4. Superior'
            ELSE '5. Pós-Grad.' END as categoria, AVG(salario_mensal) as valor
        FROM v_master GROUP BY 1 ORDER BY 1 ASC
    """).df()
    plotar_e_salvar(df_edu, 'Média Salarial por Escolaridade - RS', '01_escolaridade.png', '#27ae60', horizontal=False)

    # 2. REGIÃO METROPOLITANA (Salário)
    cidades = ('Porto Alegre', 'Cachoeirinha', 'Canoas', 'Gravataí', 'Viamão', 'Novo Hamburgo', 'São Leopoldo', 'Esteio', 'Triunfo')
    df_rmpa = con.execute(f"""
        SELECT m.Nome_Municipio as categoria, AVG(c.salario_mensal) as valor
        FROM v_master c
        JOIN dim_municipios m ON CAST(c.id_municipio AS BIGINT) = CAST(m.Codigo_Municipio_Completo AS BIGINT)
        WHERE m.Nome_Municipio IN {cidades}
        GROUP BY 1 ORDER BY 2 DESC
    """).df()
    plotar_e_salvar(df_rmpa, 'Média Salarial: Região Metropolitana de POA', '02_regiao_metropolitana.png', '#2980b9')

    # 3. VALORIZAÇÃO DO DIPLOMA (Salário por Setor)
    df_diploma = con.execute("""
        SELECT CASE cnae_2_secao
            WHEN 'C' THEN 'Indústria' WHEN 'G' THEN 'Comércio' WHEN 'H' THEN 'Transporte'
            WHEN 'J' THEN 'Informação/TI' WHEN 'K' THEN 'Financeiro' WHEN 'M' THEN 'Profissional'
            WHEN 'P' THEN 'Educação' WHEN 'Q' THEN 'Saúde' ELSE 'Outros' END as categoria, 
            AVG(salario_mensal) as valor
        FROM v_master WHERE CAST(grau_instrucao AS INT) >= 8 
        GROUP BY 1 ORDER BY 2 DESC LIMIT 8
    """).df()
    plotar_e_salvar(df_diploma, 'Média Salarial (Nível Superior) por Setor', '03_valorizacao_diploma.png', '#d35400')

    # 4. GAP POR GÊNERO (Salário)
    df_genero = con.execute("""
        SELECT CASE WHEN CAST(sexo AS INT) = 1 THEN 'Homem' ELSE 'Mulher' END as categoria, 
               AVG(salario_mensal) as valor FROM v_master GROUP BY 1
    """).df()
    plotar_e_salvar(df_genero, 'Diferença Salarial por Gênero - RS', '04_gap_genero.png', '#e74c3c', horizontal=False)

    # 5. CONTRATAÇÕES PCD (Volume)
    df_pcd = con.execute("""
        SELECT m.Nome_Municipio as categoria, COUNT(*) as valor 
        FROM v_master c 
        JOIN dim_municipios m ON CAST(c.id_municipio AS BIGINT) = CAST(m.Codigo_Municipio_Completo AS BIGINT)
        WHERE CAST(tipo_deficiencia AS INT) > 0 
        GROUP BY 1 ORDER BY 2 DESC LIMIT 10
    """).df()
    plotar_e_salvar(df_pcd, 'Contratações PCD por Cidade - RS', '05_inclusao_pcd.png', '#3498db', eh_dinheiro=False)

    # 6. PERFIL ETÁRIO (Volume - Sem 1e6)
    df_idade = con.execute("""
        SELECT CASE 
            WHEN CAST(idade AS INT) < 25 THEN 'Jovens (<25)'
            WHEN CAST(idade AS INT) BETWEEN 25 AND 45 THEN 'Adultos (25-45)'
            ELSE 'Sêniores (>45)' END as categoria, COUNT(*) as valor 
        FROM v_master GROUP BY 1 ORDER BY 1
    """).df()
    plotar_e_salvar(df_idade, 'Volume de Contratações por Faixa Etária', '06_perfil_etario.png', '#95a5a6', horizontal=False, eh_dinheiro=False)

    con.close()

def plotar_e_salvar(df, titulo, nome_arquivo, cor, horizontal=True, eh_dinheiro=True):
    plt.figure(figsize=(12, 8))
    ax = plt.gca()
    
    # Remove bordas desnecessárias
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Aplica o formatador brasileiro nos eixos (Isso remove o 1e6 automaticamente)
    formatter = ticker.FuncFormatter(lambda x, p: formatar_br(x, eh_dinheiro))
    if not horizontal:
        ax.yaxis.set_major_formatter(formatter)
    else:
        ax.xaxis.set_major_formatter(formatter)

    if horizontal:
        df = df.sort_values('valor', ascending=True)
        plt.barh(df['categoria'], df['valor'], color=cor, alpha=0.85)
        plt.xlim(0, df['valor'].max() * 1.3) 
        for i, v in enumerate(df['valor']):
            # Sem bbox (retângulo) e com cor suave
            plt.text(v + (df['valor'].max() * 0.015), i, formatar_br(v, eh_dinheiro), 
                     va='center', fontweight='bold', color='#444444')
    else:
        plt.bar(df['categoria'], df['valor'], color=cor, alpha=0.85)
        plt.ylim(0, df['valor'].max() * 1.15)
        for i, v in enumerate(df['valor']):
            plt.text(i, v + (df['valor'].max() * 0.015), formatar_br(v, eh_dinheiro), 
                     ha='center', va='bottom', fontweight='bold', color='#444444')
    
    plt.title(titulo, fontsize=15, fontweight='bold', pad=25, color='#2c3e50')
    plt.tight_layout()
    plt.savefig(nome_arquivo)
    plt.close()
    print(f"📸 Gráfico Minimalista Salvo: {nome_arquivo}")

if __name__ == "__main__":
    preparar_view_analitica()
    executar_pipeline_completo()
    print("\n✅ Todos os gráficos foram gerados sem erros e com design limpo!")