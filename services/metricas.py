import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ARQUIVO = BASE / "data" / "sales_clean.csv"


def carregar_dados():
    df = pd.read_csv(
        ARQUIVO,
        sep=";",
        decimal=",",
        encoding="utf-8-sig"
    )

    df["data"] = pd.to_datetime(
        df["data"],
        format="%d/%m/%Y"
    )

    return df


def filtrar_concluidos(df):
    return df[df["status"] == "Concluído"]


def receita_total(df):
    dados = filtrar_concluidos(df)
    return round(dados["receita"].sum(), 2)


def total_pedidos(df):
    dados = filtrar_concluidos(df)
    return dados["pedido"].nunique()


def ticket_medio(df):
    pedidos = total_pedidos(df)

    if pedidos == 0:
        return 0

    return round(receita_total(df) / pedidos, 2)


def clientes_unicos(df):
    dados = filtrar_concluidos(df)
    return dados["cliente"].nunique()


def taxa_cancelamento(df):
    total = df["pedido"].nunique()

    if total == 0:
        return 0

    cancelados = df[
        df["status"] == "Cancelado"
    ]["pedido"].nunique()

    return round((cancelados / total) * 100, 2)


def receita_media_cliente(df):
    clientes = clientes_unicos(df)

    if clientes == 0:
        return 0

    return round(receita_total(df) / clientes, 2)


if __name__ == "__main__":

    df = carregar_dados()

    print("===== INDICADORES DE VENDAS =====")
    print(f"Receita total: R$ {receita_total(df):,.2f}")
    print(f"Pedidos concluídos: {total_pedidos(df)}")
    print(f"Ticket médio: R$ {ticket_medio(df):,.2f}")
    print(f"Clientes únicos: {clientes_unicos(df)}")
    print(f"Taxa de cancelamento: {taxa_cancelamento(df)}%")
    print(f"Receita média por cliente: R$ {receita_media_cliente(df):,.2f}")