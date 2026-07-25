# Credit Risk Scoring — Case Datarisk (Junior DS)

**Autor:** [Mayerikson](https://github.com/Mayerikson)

Projeto de portfólio | Pipeline profissional de risco de crédito

Inspirado em padrões de engenharia utilizados por empresas como Nubank, iFood, Mercado Livre, Stone e QuintoAndar.

---

# Visão Geral

Este repositório apresenta uma solução completa para **Credit Risk Scoring**, desenvolvida como resposta ao case técnico para **Junior Data Scientist** da **Datarisk**.

O objetivo é prever a probabilidade de uma cobrança mensal tornar-se inadimplente (**atraso ≥ 5 dias**).

Mais do que resolver um desafio técnico, este projeto foi estruturado como um **pipeline de Machine Learning próximo ao ambiente de produção**, demonstrando boas práticas de Ciência de Dados, Engenharia de Dados e Engenharia de Software.

O projeto contempla:

- Data Engineering
- Data Quality
- Exploratory Data Analysis (EDA)
- Feature Engineering com prevenção de Data Leakage
- Modelagem Estatística
- Machine Learning (Baseline + Ensemble Models)
- Explainable AI (SHAP e Permutation Importance)
- Avaliação Temporal (Out-of-Time Validation)
- Tradução dos resultados para o negócio
- Documentação profissional

---

# Arquitetura do Projeto

```text
datarisk-credit-risk/
├── configs/
│   └── *.yaml
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── docs/
│   ├── 01_project_blueprint.md
│   ├── 02_data_dictionary.md
│   ├── 03_decision_log.md
│   ├── 04_risk_register.md
│   └── 05_project_conventions.md
│
├── models/
│
├── notebooks/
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
│
├── reports/
│   └── figures/
│
├── src/
│   ├── data/
│   ├── features/
│   ├── modeling/
│   ├── visualization/
│   └── utils/
│
├── tests/
│
├── Makefile
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

# Tecnologias Utilizadas

- Python
- Pandas
- NumPy
- Scikit-Learn
- LightGBM
- XGBoost
- Random Forest
- SHAP
- Matplotlib
- Seaborn
- Jupyter Notebook

---

# Como Executar

## 1. Clone o repositório

```bash
git clone https://github.com/Mayerikson/datarisk-credit-risk-portfolio.git

cd datarisk-credit-risk-portfolio
```

## 2. Crie um ambiente virtual

### Linux / Mac

```bash
python -m venv .venv

source .venv/bin/activate
```

### Windows

```powershell
python -m venv .venv

.venv\Scripts\activate
```

---

## 3. Instale as dependências

```bash
make install-dev
```

ou

```bash
pip install -r requirements.txt
```

---

## 4. Coloque os arquivos do case

Inserir dentro de:

```
data/raw/
```

os seguintes arquivos:

```
base_cadastral.csv

base_info.csv

base_pagamentos_desenvolvimento.csv

base_pagamentos_teste.csv
```

---

## 5. Execute os notebooks

Na seguinte ordem:

```
00 → 08
```

---

# Pipeline Analítico

1. Entendimento dos dados
2. Data Cleaning
3. Definição da variável Target
4. Feature Engineering
5. Modelagem Baseline
6. Comparação de Modelos
7. Interpretabilidade
8. Relatório Executivo

---

# Principais Resultados

A validação foi realizada utilizando **divisão temporal**, simulando um cenário real de produção.

| Modelo | ROC-AUC | PR-AUC | KS | Brier Score |
|---------|---------|--------|-----|-------------|
| Baseline | 0.500 | 0.063 | 0.000 | 0.059 |
| Random Forest | 0.938 | 0.564 | 0.754 | 0.118 |
| XGBoost | 0.934 | 0.561 | 0.718 | 0.071 |
| **LightGBM** | **0.936** | **0.591** | **0.728** | **0.082** |

---

## Informações importantes

**Taxa de inadimplência**

- **7,02%**

**Melhor modelo**

- LightGBM

**Threshold recomendado**

- **0,15**

Com esse limiar:

- aproximadamente **96% dos inadimplentes são identificados**
- cerca de **34% da base é sinalizada para ação preventiva**

---

# Impacto para o Negócio

## Priorização da cobrança

O modelo permite concentrar esforços apenas nos clientes de maior risco, reduzindo custos operacionais.

## Principais drivers de risco

As variáveis mais importantes foram relacionadas ao comportamento histórico do cliente:

- `hist_inad_rate`
- `hist_atraso_mean`

confirmando que histórico de pagamento é o maior indicador de risco.

## Robustez temporal

Durante fevereiro e março de 2020 houve aumento da inadimplência (COVID-19), chegando entre **14% e 16%**.

Após esse período a taxa retornou ao padrão histórico.

A validação foi realizada considerando o período pós-pico para reduzir viés temporal.

## Qualidade do Score

O modelo apresenta excelente capacidade de ordenação dos clientes (**KS ≈ 0,73**).

Para utilização em cálculo de **Expected Loss**, recomenda-se etapa adicional de calibração.

---

# Próximos Passos

- Calibração de probabilidades (Isotonic Regression / Platt Scaling)
- Monitoramento de PSI e CSI por safra
- Estratégia específica para clientes sem histórico
- API de Scoring
- Deploy em produção
- Otimização de hiperparâmetros com Optuna
- Monitoramento de Concept Drift

---

# Licença

Este projeto está licenciado sob a **MIT License**.

Sinta-se à vontade para utilizá-lo como referência em estudos ou projetos de portfólio.
