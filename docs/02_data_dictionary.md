# 02 — Data Dictionary

> Atualizado após o primeiro load real dos CSVs oficiais do case Datarisk (2026-07-25).

## Visão geral

| Dataset | Linhas | Colunas | Null médio | Descrição |
|---------|--------|---------|------------|-----------|
| base_cadastral | 1.315 | 8 | 15.6% | Dados estáticos do cliente |
| base_info | 24.401 | 4 | 2.0% | Snapshot mensal (renda + funcionários) |
| base_pagamentos_desenvolvimento | 77.414 | 7 | 0.2% | Histórico de cobranças (treino) |
| base_pagamentos_teste | 12.275 | 6 | 0.2% | Cobranças a pontuar (sem DATA_PAGAMENTO) |

## 1. base_cadastral.csv

| Coluna | Tipo | Null % | Cardinalidade | Descrição | Notas |
|--------|------|--------|---------------|-----------|-------|
| ID_CLIENTE | string | 0% | 1.315 (PK) | Identificador único do cliente | |
| DATA_CADASTRO | date (YYYY-MM-DD) | 0% | - | Data de cadastro | |
| DDD | string | 18.0% | - | DDD telefônico | Alguns valores com parênteses |
| FLAG_PF | string | 95.0% | 2 (X / null) | Flag pessoa física | Quase sempre nulo |
| SEGMENTO_INDUSTRIAL | categorical | 6.3% | 3 + null | Serviços / Comércio / Indústria | |
| DOMINIO_EMAIL | categorical | 2.3% | ~7 | Domínio do e-mail | YAHOO, GMAIL, HOTMAIL... |
| PORTE | categorical | 3.1% | 3 + null | PEQUENO / MEDIO / GRANDE | |
| CEP_2_DIG | string | 0% | - | 2 primeiros dígitos do CEP | Proxy de região |

## 2. base_info.csv

| Coluna | Tipo | Null % | Descrição |
|--------|------|--------|-----------|
| ID_CLIENTE | string | 0% | FK → cadastral |
| SAFRA_REF | string (YYYY-MM) | 0% | Mês de referência |
| RENDA_MES_ANTERIOR | float | 2.9% | Renda do mês anterior |
| NO_FUNCIONARIOS | float | 5.1% | Número de funcionários |

Grain: 1 linha por (ID_CLIENTE, SAFRA_REF).

## 3. base_pagamentos_desenvolvimento.csv

| Coluna | Tipo | Null % | Descrição |
|--------|------|--------|-----------|
| ID_CLIENTE | string | 0% | FK → cadastral |
| SAFRA_REF | string (YYYY-MM) | 0% | Safra de referência |
| DATA_EMISSAO_DOCUMENTO | date | 0% | Data de emissão |
| DATA_PAGAMENTO | date | 0% | Data efetiva de pagamento |
| DATA_VENCIMENTO | date | 0% | Data de vencimento |
| VALOR_A_PAGAR | float | 1.5% | Valor da cobrança |
| TAXA | float | 0% | Taxa associada |

**Target:** `inadimplencia = 1` se `(DATA_PAGAMENTO - DATA_VENCIMENTO) >= 5 dias`.

- Taxa observada: **~7,0%**
- Safras: 2018-08 → 2021-06 (35 safras)

## 4. base_pagamentos_teste.csv

Mesmo schema de desenvolvimento, **sem** `DATA_PAGAMENTO`.

- Safras: 2021-07 → 2021-11
- Objetivo: gerar probabilidade de inadimplência para cada linha

## Integridade referencial

| Relação | Cobertura |
|---------|-----------|
| pagamentos_dev → cadastral | 100% |
| pagamentos_test → cadastral | ~99,7% |
| info → cadastral | Alta (alguns clientes só em info) |

## Observações de qualidade

1. `FLAG_PF` tem 95% de nulos → baixa utilidade.
2. `DDD` contém valores com parênteses (ex.: `(3`) → precisa limpeza.
3. Datas no formato ISO `YYYY-MM-DD` (usar `format="%Y-%m-%d"`).
4. `VALOR_A_PAGAR` tem ~1,5% de nulos no desenvolvimento.
5. Target altamente desbalanceado (~7% positivo) → priorizar PR-AUC e KS.
