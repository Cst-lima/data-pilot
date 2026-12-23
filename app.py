import streamlit as st
import pandas as pd
import plotly.express as px
from agents.agente import perguntar

from services.metricas import (
    carregar_dados,
    receita_total,
    total_pedidos,
    ticket_medio,
    clientes_unicos,
    taxa_cancelamento,
    receita_media_cliente
)

# Configuração da página
st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)

# Carregar dados
df = carregar_dados()

# Título
st.title("📊 Data Pilot")
st.subheader("Análise Inteligente de Vendas")

# Menu lateral
menu = st.sidebar.radio(
    "Navegação",
    ["Dashboard", "Chat com IA"]
)

if menu == "Dashboard":

    st.header("Indicadores de Vendas")

    # Filtro de categoria
    categorias = ["Todas"] + sorted(
        df["categoria"].unique().tolist()
    )

    categoria = st.selectbox(
        "Selecione a categoria",
        categorias
    )

    if categoria != "Todas":
        dados = df[df["categoria"] == categoria]
    else:
        dados = df

    # Indicadores
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "💰 Receita Total",
        f"R$ {receita_total(dados):,.2f}"
    )

    col2.metric(
        "📦 Pedidos Concluídos",
        total_pedidos(dados)
    )

    col3.metric(
        "🛒 Ticket Médio",
        f"R$ {ticket_medio(dados):,.2f}"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "👥 Clientes Únicos",
        clientes_unicos(dados)
    )

    col5.metric(
        "❌ Taxa de Cancelamento",
        f"{taxa_cancelamento(dados)}%"
    )

    col6.metric(
        "⭐ Receita Média por Cliente",
        f"R$ {receita_media_cliente(dados):,.2f}"
    )

    # Receita mensal
    st.subheader("📈 Receita por Mês")

    concluidos = dados[
        dados["status"] == "Concluído"
    ].copy()

    concluidos["mes"] = (
        concluidos["data"].dt.to_period("M").astype(str)
    )

    receita_mensal = (
        concluidos.groupby("mes")["receita"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        receita_mensal,
        x="mes",
        y="receita",
        markers=True,
        title="Evolução da Receita Mensal"
    )

    st.plotly_chart(fig, use_container_width=True)
        # Ranking das 5 cidades com maior receita
    st.subheader("🏆 Top 5 Cidades por Receita")

    receita_cidades = (
        concluidos.groupby("cidade", as_index=False)["receita"]
        .sum()
        .sort_values("receita", ascending=False)
        .head(5)
    )

    fig_cidades = px.bar(
        receita_cidades,
        x="receita",
        y="cidade",
        orientation="h",
        text="receita",
        title="As 5 Cidades com Maior Receita",
        labels={
            "receita": "Receita (R$)",
            "cidade": "Cidade"
        }
    )

    fig_cidades.update_traces(
        texttemplate="R$ %{text:,.2f}",
        textposition="outside"
    )

    fig_cidades.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        }
    )

    st.plotly_chart(
        fig_cidades,
        width="stretch"
    )

elif menu == "Chat com IA":

    st.header("🤖 Converse com seus Dados")

    st.write(
        "Faça perguntas sobre os indicadores de vendas. "
        "A inteligência artificial consultará os cálculos "
        "realizados pelo Python."
    )

    # Criar histórico da conversa
    if "mensagens" not in st.session_state:
        st.session_state.mensagens = []

    # Exibir mensagens anteriores
    for mensagem in st.session_state.mensagens:
        with st.chat_message(mensagem["role"]):
            st.markdown(mensagem["content"])

    # Campo para digitar perguntas
    pergunta = st.chat_input(
        "Digite sua pergunta sobre as vendas..."
    )

    if pergunta:

        # Mostrar pergunta
        st.session_state.mensagens.append({
            "role": "user",
            "content": pergunta
        })

        with st.chat_message("user"):
            st.markdown(pergunta)

        # Consultar agente de IA
        with st.chat_message("assistant"):

            with st.spinner("Analisando os dados..."):
                try:
                    resposta = perguntar(pergunta)
                except Exception:
                    resposta = (
                        "Não foi possível consultar o OpenRouter. "
                        "Verifique sua conexão e tente novamente."
                    )

            st.markdown(resposta)

        # Guardar resposta
        st.session_state.mensagens.append({
            "role": "assistant",
            "content": resposta
        })