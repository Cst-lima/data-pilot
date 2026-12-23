# 📊 Data Pilot - Análise Inteligente de Vendas com IA

Projeto desenvolvido como parte do desafio **Data Pilot - Análise Inteligente de Dados com Agentes de IA**, da Digital Innovation One (DIO).

O objetivo é construir uma aplicação de análise de vendas utilizando Python, permitindo visualizar indicadores e consultar informações por meio de inteligência artificial.

## 🚀 Funcionalidades

### 📊 Dashboard Interativo

O painel apresenta os seguintes indicadores:

- Receita total
- Quantidade de pedidos concluídos
- Ticket médio
- Clientes únicos
- Taxa de cancelamento
- Receita média por cliente

Também possui:

- Filtro por categoria
- Gráfico de evolução da receita mensal
- Ranking das cinco cidades com maior receita

### 🤖 Chat com Inteligência Artificial

O Data Pilot permite realizar perguntas em linguagem natural sobre os dados de vendas.

Exemplos:

- Qual foi a receita total?
- Quantos pedidos foram concluídos?
- Qual foi o ticket médio?
- Quantos clientes únicos compraram?
- Qual foi a taxa de cancelamento?
- Qual foi a receita média por cliente?

A aplicação utiliza o OpenRouter para interpretar as perguntas e selecionar funções Python responsáveis pelos cálculos.

**Os indicadores são calculados pelo Python. A inteligência artificial apenas interpreta as perguntas e apresenta os resultados.**

## 🛠️ Tecnologias Utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter
- Python-dotenv
- OpenAI SDK
- Git e GitHub

## 📁 Estrutura do Projeto

    data-pilot/
    ├── agents/
    │   ├── agente.py
    │   └── teste_conexao.py
    ├── data/
    │   ├── sales.csv
    │   └── sales_clean.csv
    ├── images/
    │   ├── dashboard.png
    │   └── chat.png
    ├── services/
    │   ├── tratamento.py
    │   └── metricas.py
    ├── app.py
    ├── requirements.txt
    ├── .env.example
    ├── .gitignore
    └── README.md

## 📂 Origem e Tratamento dos Dados

O projeto utiliza o arquivo `sales.csv`, disponibilizado como base de vendas no desafio da DIO.

O tratamento dos dados é realizado com Pandas e inclui:

1. Importação do CSV original.
2. Remoção de registros duplicados.
3. Conversão das datas.
4. Padronização dos status dos pedidos.
5. Conversão dos campos numéricos.
6. Cálculo da receita pela multiplicação da quantidade pelo preço.
7. Exportação do arquivo tratado.

O arquivo original contém 1.003 registros. Após a remoção de duplicidades, restam 993 registros.

## ⚙️ Como Instalar e Executar

### 1. Clonar o repositório

    git clone URL_DO_REPOSITORIO
    cd data-pilot

Substitua `URL_DO_REPOSITORIO` pelo endereço do projeto no GitHub.

### 2. Criar o ambiente virtual

    python -m venv .venv

### 3. Ativar o ambiente virtual

No Windows:

    .\.venv\Scripts\Activate.ps1

### 4. Instalar as dependências

    python -m pip install -r requirements.txt

### 5. Configurar o OpenRouter

Crie uma chave de API no OpenRouter.

Copie o arquivo `.env.example` para `.env`.

Preencha:

    OPENROUTER_API_KEY=SUA_CHAVE
    OPENROUTER_MODEL=openrouter/free

O arquivo `.env` não deve ser publicado no GitHub.

### 6. Executar o tratamento dos dados

    python services/tratamento.py

### 7. Executar o dashboard

    python -m streamlit run app.py

A aplicação estará disponível em:

http://localhost:8501

## 🧠 Ferramentas Disponíveis para a IA

O agente pode executar as seguintes funções:

| Ferramenta | Descrição |
|---|---|
| receita_total | Calcula a receita dos pedidos concluídos |
| total_pedidos | Conta os pedidos concluídos |
| ticket_medio | Calcula o ticket médio |
| clientes_unicos | Conta os clientes distintos |
| taxa_cancelamento | Calcula a taxa de cancelamento |
| receita_media_cliente | Calcula a receita média por cliente |

As funções utilizam os dados tratados e retornam os valores calculados pelo Python.

## ⭐ Melhorias Implementadas

Além das funcionalidades originais, foram desenvolvidas duas melhorias:

**1. Receita média por cliente**

Indicador que relaciona a receita total à quantidade de clientes únicos com pedidos concluídos.

**2. Ranking das cinco cidades com maior receita**

Gráfico interativo que apresenta as cinco cidades com maior faturamento, considerando apenas pedidos concluídos.

## 📸 Demonstração

### Dashboard de Vendas

![Dashboard de Vendas](images/dashboard.png)

### Chat com Inteligência Artificial

![Chat com IA](images/chat.png)


## 🔐 Segurança

A chave de API é armazenada no arquivo `.env`, que está incluído no `.gitignore`.

O projeto utiliza o modelo gratuito `openrouter/free`, sujeito aos limites de disponibilidade do OpenRouter.

## 🎓 Aprendizados

Durante o desenvolvimento, foram aplicados conceitos de:

- Tratamento de dados com Pandas
- Desenvolvimento de dashboards com Streamlit
- Visualização de dados com Plotly
- Integração com APIs de modelos de linguagem
- Chamada de funções por agentes de IA
- Organização e documentação de projetos Python

## 👨‍💻 Autor

**Francisco Crisanto Lima de Paula**

Projeto desenvolvido para o desafio da DIO.
