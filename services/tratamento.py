import pandas as pd
from pathlib import Path
import unicodedata

BASE = Path(__file__).resolve().parent.parent

ARQUIVO_ORIGINAL = BASE / "data" / "sales.csv"
ARQUIVO_LIMPO = BASE / "data" / "sales_clean.csv"


def normalizar_status(valor):
    texto = str(valor).strip().lower()

    texto = "".join(
        letra for letra in unicodedata.normalize("NFD", texto)
        if unicodedata.category(letra) != "Mn"
    )

    status = {
        "concluido": "Concluído",
        "cancelado": "Cancelado",
        "pendente": "Pendente"
    }

    return status.get(texto, "Desconhecido")


def tratar_dados():

    # Importar arquivo CSV
    df = pd.read_csv(ARQUIVO_ORIGINAL)

    # Remover duplicidades
    df = df.drop_duplicates().copy()

    # Converter datas
    df["data"] = pd.to_datetime(
        df["data"],
        format="%d/%m/%Y"
    )

    # Padronizar status
    df["status"] = df["status"].apply(normalizar_status)

    # Converter valores numéricos
    df["quantidade"] = pd.to_numeric(df["quantidade"])
    df["preco"] = pd.to_numeric(df["preco"])

    # Calcular receita
    df["receita"] = (
        df["quantidade"] * df["preco"]
    ).round(2)

    # Salvar arquivo tratado
    df.to_csv(
        ARQUIVO_LIMPO,
        sep=";",
        decimal=",",
        index=False,
        date_format="%d/%m/%Y",
        encoding="utf-8-sig"
    )

    print("Tratamento concluído com sucesso!")
    print(f"Total de registros: {len(df)}")
    print(f"Arquivo gerado: {ARQUIVO_LIMPO}")


if __name__ == "__main__":
    tratar_dados()