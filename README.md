# Credit Risk Scoring — Case Datarisk (Junior DS)

**Autor:** [mayerikson](https://github.com/Mayerikson)

Projeto de portfólio | Pipeline profissional de risco de crédito  
Inspirado em padrões de engenharia de Nubank, iFood, Mercado Livre, Stone e QuintoAndar.

---

## 1. Visão geral

Este repositório contém uma solução completa de **score de risco de crédito**, desenvolvida como resposta ao case técnico de Junior Data Scientist da **Datarisk**.

**Problema de negócio:** prever a probabilidade de uma cobrança mensal se tornar inadimplente (atraso no pagamento ≥ 5 dias).

A solução não busca apenas “resolver o case”, e sim servir como **projeto de portfólio orientado a produção**, demonstrando:

- Boas práticas de Software Engineering  
- Data Engineering e qualidade de dados  
- Análise exploratória (EDA)  
- Feature engineering com segurança temporal (anti-leakage)  
- Machine Learning (baseline + ensembles de árvore)  
- Explicabilidade do modelo (SHAP, Permutation Importance)  
- Tradução para negócio e análise de risco  
- Documentação profissional e registro de decisões  

---

## 2. Arquitetura do projeto

```text
datarisk-credit-risk/
├── configs/                 # Configurações YAML
├── data/
│   ├── raw/                 # CSVs originais (gitignored)
│   ├── processed/           # Dados limpos e features
│   └── external/            # Enriquecimentos externos
├── docs/                    # Documentação do projeto
│   ├── 01_project_blueprint.md
│   ├── 02_data_dictionary.md
│   ├── 03_decision_log.md
│   ├── 04_risk_register.md
│   └── 05_project_conventions.md
├── models/                  # Modelos serializados
├── notebooks/               # Orquestração + narrativa
│   ├── 00_project_setup.ipynb
│   ├── 00_build_src.ipynb
│   ├── 01_data_loading_understanding.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_target_definition.ipynb
│   ├── 04_feature_engineering.ipynb
│   ├── 05_baseline_model.ipynb
│   ├── 06_model_comparison.ipynb
│   ├── 07_model_interpretability.ipynb
│   └── 08_business_report.ipynb
├── reports/figures/         # Gráficos gerados
├── src/                     # Código reutilizável de produção
│   ├── data/                # Load, validação, profiling, leakage
│   ├── features/            # Feature engineering
│   ├── modeling/            # Treino, avaliação, explicação, scoring
│   ├── visualization/       # Utilitários de plot
│   └── utils/               # Config, logger, helpers
├── tests/                   # Testes unitários
├── Makefile
├── pyproject.toml
├── requirements.txt
└── README.md





# 1. Clonar o repositório
git clone https://github.com/Mayerikson/datarisk-credit-risk-portfolio.git
cd datarisk-credit-risk-portfolio

# 2. Criar ambiente virtual
python -m venv .venv
source .venv/bin/activate      # Linux/Mac
# .venv\Scripts\activate       # Windows

# 3. Instalar dependências
make install-dev
# ou: pip install -r requirements.txt

# 4. Colocar os CSVs em data/raw/
#    - base_cadastral.csv
#    - base_info.csv
#    - base_pagamentos_desenvolvimento.csv
#    - base_pagamentos_teste.csv

# 5. Executar os notebooks na ordem (00 → 08)




---

Cole isso no `README.md` do repositório (Edit → substituir tudo → Commit).  
O GitHub vai renderizar a tabela e a estrutura de pastas corretamente.
