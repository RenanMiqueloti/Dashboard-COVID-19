# Dashboard COVID-19

Dashboard simples em Streamlit para acompanhar novos casos diarios de COVID-19 a partir da serie temporal publica da Johns Hopkins.

## O que o projeto faz

- baixa os dados diretamente do repositorio publico da Johns Hopkins
- agrupa os casos por pais
- calcula novos casos diarios
- gera media movel de 7 dias
- exibe metricas e grafico interativo com Plotly

## Stack

- Python
- Streamlit
- pandas
- Plotly

## Estrutura

```text
.
|-- app.py
|-- requirements.txt
`-- README.md
```

## Como executar

```bash
git clone https://github.com/RenanMiqueloti/Dashboard-COVID-19.git
cd Dashboard-COVID-19
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Depois disso, abra `http://localhost:8501`.

## Fonte dos dados

Os dados sao lidos em tempo de execucao do dataset publico:

`https://github.com/CSSEGISandData/COVID-19`

## Observacoes

- o dashboard depende de acesso a internet para carregar a base
- mudancas futuras na estrutura do dataset podem exigir ajuste no codigo
