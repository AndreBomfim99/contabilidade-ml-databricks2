# Finance ML Analyzer

Sistema inteligente de análise financeira com Machine Learning, Databricks e Delta Lake.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Databricks](https://img.shields.io/badge/Databricks-Community-orange.svg)](https://databricks.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Databricks Notebooks](https://img.shields.io/badge/Databricks-Notebooks-FF3621?logo=databricks)](https://github.com/AndreBomfim99/contabilidade-ml-databricks)
[![Streamlit App](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit)](https://seu-app.streamlit.app/)

> **🔗 Notebooks Databricks:** Este é o repositório da aplicação local. Todo o trabalho foi feito em outro repositório commitado diretamente do Databricks. Para acessar esse repositório no qual estão os notebooks Databricks (pipelines de dados e modelos ML), visite: [contabilidade-ml-databricks](https://github.com/AndreBomfim99/contabilidade-ml-databricks)


## Objetivo

Demonstrar habilidades profissionais em:

- **Contabilidade:** DRE, Fluxo de Caixa, Indicadores Financeiros
- **Databricks:** Delta Lake, MLflow, AutoML, Feature Store
- **Machine Learning:** 4 modelos (Classificação, Anomalias, Clustering, Previsão)
- **Python:** Estrutura modular, boas práticas de desenvolvimento
- **Dashboard:** Streamlit com visualizações interativas

## Arquitetura

```
Extratos Bancários (CSV)
          ↓
Bronze Layer (Delta) - Dados brutos + auditoria
          ↓
Silver Layer (Delta) - Dados limpos + validados
          ↓
Gold Layer (Delta) - Agregações contábeis
          ↓
Machine Learning (4 modelos) + MLflow
          ↓
Dashboard Streamlit
```

### Arquitetura Medalhão (Medallion Architecture)

O projeto segue a arquitetura de dados moderna com três camadas:

- **Bronze:** Dados brutos com auditoria e timestamp
- **Silver:** Dados limpos, validados e enriquecidos
- **Gold:** Agregações de negócio prontas para consumo

## Funcionalidades

### Contabilidade
- DRE (Demonstração do Resultado do Exercício)
- Fluxo de Caixa Mensal com saldo acumulado
- Indicadores Financeiros (Margem líquida, ROI, rentabilidade)
- Validação e conciliação automática de dados

### Machine Learning

| Modelo | Objetivo | Performance |
|--------|----------|-------------|
| **Random Forest** | Classificação automática de transações | 92% accuracy |
| **Isolation Forest** | Detecção de anomalias financeiras | 5% anomalias detectadas |
| **K-Means** | Segmentação de padrões de gastos | 3 clusters identificados |
| **Prophet** | Previsão de fluxo de caixa | MAPE 15% (6 meses) |

### Dashboard Streamlit
- **Visão Geral:** KPIs principais e resumo executivo
- **DRE e Fluxo de Caixa:** Visualizações detalhadas por período
- **Análises Avançadas:** Insights dos modelos de ML
- **Explorador de Dados:** Filtros e drill-down interativo

## Stack Tecnológica

**Data Platform**
- Databricks Community Edition
- Delta Lake (ACID transactions)
- Apache Spark (PySpark)

**Machine Learning**
- Scikit-learn (classificação, clustering, anomalias)
- Prophet (séries temporais)
- MLflow (tracking e registry)

**Interface e Visualização**
- Streamlit
- Plotly / Matplotlib
- Pandas

**Linguagens e Ferramentas**
- Python 3.9+
- SQL (Spark SQL)
- Git / GitHub

## Como Executar

### Pré-requisitos

- Python 3.9 ou superior
- Conta Databricks Community Edition
- Token de acesso Databricks
- Git

### Instalação Local

**1. Clone o repositório:**
```bash
git clone https://github.com/AndreBomfim99/contabilidade-ml-databricks.git
cd contabilidade-ml-databricks/local
```

**2. Crie ambiente virtual:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate


**3. Instale dependências:**
```bash
pip install -r requirements.txt
```

**4. Configure credenciais:**
```bash
cp .env.example .env
# Edite .env com suas credenciais Databricks:
# DATABRICKS_HOST=https://community.cloud.databricks.com
# DATABRICKS_TOKEN=seu_token_aqui
```

**5. Execute o dashboard:**
```bash
streamlit run app/dashboard/streamlit_app.py
```

**6. Acesse:**
```
http://localhost:8501
```

### Configuração Databricks

**1. Importe os notebooks:**
- Acesse sua workspace do Databricks
- Importe os notebooks da pasta `databricks/`
- Organize conforme a estrutura de pastas

**2. Configure o cluster:**
- Runtime: 13.3 LTS ou superior
- Node: Single Node (Community Edition)
- Python: 3.9+

**3. Execute os notebooks na ordem:**
1. `02-bronze-layer/01_load_bronze_transacoes.ipynb`
2. `03-silver-layer/01_clean_silver_transacoes.ipynb`
3. `04-gold-layer/01_contabilidade_gold.ipynb`
4. `05-ml-models/01_ml_feature_engineering.ipynb`
5. `05-ml-models/02_ml_time_series_forecast.ipynb`
6. `05-ml-models/03_ml_automl_classification.ipynb`
7. `05-ml-models/04_ml_feature_store.ipynb`

## Estrutura do Projeto

### Repositório Local
```
contabilidade-ml-databricks/
├── databricks/                # Notebooks Databricks
│   ├── 02-bronze-layer/
│   ├── 03-silver-layer/
│   ├── 04-gold-layer/
│   └── 05-ml-models/
│
├── local/                     # Desenvolvimento local
│   ├── app/
│   │   ├── config/           # Configurações
│   │   ├── database/         # Conector Databricks
│   │   └── dashboard/        # Dashboard Streamlit
│   ├── data/                 # Dados de exemplo
│   ├── tests/                # Testes unitários
│   ├── requirements.txt
│   └── .env.example
│
├── .gitignore
└── README.md
```

### Databricks Workspace
```
Workspace/finance-ml-project/
├── 01-data-ingestion/        # Ingestão de dados
├── 02-bronze-layer/          # Raw data + auditoria
├── 03-silver-layer/          # Cleaned data
├── 04-gold-layer/            # Business aggregations
├── 05-ml-models/             # Machine Learning
└── utils/                    # Funções auxiliares
```

## Databases e Tabelas

### Bronze Layer
- `finance_bronze.transacoes_bronze` - Dados brutos com auditoria

### Silver Layer
- `finance_silver.transacoes_silver` - Dados limpos e enriquecidos

### Gold Layer
- `finance_gold.dre_mensal` - DRE mensal
- `finance_gold.fluxo_caixa_mensal` - Fluxo de caixa com saldo acumulado
- `finance_gold.indicadores_anuais` - Indicadores financeiros consolidados

### ML Feature Store
- `finance_ml.categoria_features` - Features agregadas por categoria

## Aprendizados e Competências

### Contabilidade
- Cálculo de DRE completo (Receitas, Custos, Despesas, Lucro)
- Análise de fluxo de caixa operacional
- Indicadores financeiros (margem líquida, rentabilidade)
- Validações e conciliações contábeis

### Databricks e Engenharia de Dados
- Arquitetura Medalhão (Bronze/Silver/Gold)
- Delta Lake com transações ACID
- Otimização de queries com particionamento
- MLflow para tracking de experimentos
- Feature Store para reutilização de features
- AutoML para seleção de modelos

### Machine Learning
- Feature engineering (criação de 12+ features)
- Classificação supervisionada (Random Forest, Gradient Boosting)
- Detecção de anomalias (Isolation Forest)
- Clustering não-supervisionado (K-Means)
- Previsão de séries temporais (Prophet)
- Avaliação de modelos (accuracy, F1-score, MAPE, silhouette)
- Interpretabilidade (feature importance, confusion matrix)

### Desenvolvimento e Boas Práticas
- Estrutura modular e reutilizável
- Documentação clara de código
- Versionamento com Git/GitHub
- Separação de ambientes (dev/prod)
- Gerenciamento de configurações (.env)
- Testes e validações

## Métricas do Projeto

**Volume de Dados**
- 50.000+ transações processadas
- 7 tabelas Delta (Bronze, Silver, Gold)
- 6 meses de histórico financeiro

**Performance dos Modelos**
- Random Forest: 92% accuracy na classificação
- Isolation Forest: 5% de anomalias detectadas
- K-Means: 3 clusters com silhouette score 0.65
- Prophet: MAPE 15% na previsão de 6 meses

**Dashboard**
- Tempo de resposta: < 2 segundos
- Queries otimizadas com Delta Lake
- Visualizações interativas em tempo real

## Roadmap Futuro

- [ ] Integração com APIs bancárias reais
- [ ] Deploy em produção (AWS/Azure)
- [ ] Alertas automáticos de anomalias
- [ ] Modelo de recomendação de investimentos
- [ ] API REST para consumo externo
- [ ] Testes automatizados (pytest)
- [ ] CI/CD com GitHub Actions

## Contribuindo

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'feat: adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request


## Contato

**André Bomfim da Silva**

- LinkedIn: [linkedin.com/in/andre-bomfim](https://www.linkedin.com/in/andre-bomfim/)
- GitHub: [github.com/AndreBomfim99](https://github.com/AndreBomfim99)
- Email: andre.bomfim99@gmail.com

---

*Projeto criado para demonstração de habilidades em Engenharia de Dados, Machine Learning e Análise Financeira.*