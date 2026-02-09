# 📊 Análise Estratégica do Mercado de Trabalho - RS 2024

## 🚀 Sobre o Projeto
Como Gerente Comercial em transição para a área de Dados, desenvolvi este projeto para diagnosticar o panorama salarial do Rio Grande do Sul. Utilizei microdados do **Novo CAGED** (quase 3 milhões de registros) para extrair insights reais sobre remuneração, escolaridade e dinâmica regional.

O objetivo foi responder a perguntas de negócio: 
* Onde estão as melhores oportunidades de contratação na Região Metropolitana?
* Qual o real retorno financeiro de uma Pós-Graduação no RS?
* Como a especialização industrial impacta o custo da mão de obra?

---

## 🛠️ Tecnologias e Metodologia
* **Python & DuckDB**: Processamento de Big Data com performance analítica.
* **SQL**: Modelagem de dados (Joins entre tabelas Fato e Dimensão).
* **Tratamento de Outliers**: Limpeza estatística (Percentil 99) para remover ruídos e erros de preenchimento, garantindo médias fidedignas.
* **Padronização BR**: Formatação de dados seguindo o padrão contábil brasileiro (R$, pontos e vírgulas).

---

## 📈 Principais Insights (Diagnóstico)

### 1. O Salto da Qualificação
A análise de **Grau de Instrução** revela que um profissional com Pós-Graduação no RS ganha, em média, o dobro de um profissional com Ensino Superior completo, evidenciando um mercado que premia a especialização extrema.

### 2. Hub Regional: POA vs. Região Metropolitana
Comparando **Cachoeirinha** e **Porto Alegre**, identificamos um gap salarial estratégico. Cidades com forte polo industrial ou logístico apresentam médias competitivas que podem influenciar a decisão de abertura de novas filiais comerciais.

### 3. Valorização do Diploma por Setor
Identificamos que os setores de **Informação/TI** e **Indústria** são os que oferecem a maior valorização salarial para portadores de diploma de nível superior.

---

## 📂 Como Rodar este Projeto
1. Clone o repositório.
2. Certifique-se de ter o arquivo `caged_rs.db` na raiz (gerado via BigQuery).
3. Execute o script:
   ```bash
   python scripts/analise_final.py