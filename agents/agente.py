import os
import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from services.metricas import (
    carregar_dados,
    receita_total,
    total_pedidos,
    ticket_medio,
    clientes_unicos,
    taxa_cancelamento,
    receita_media_cliente
)

# Configuração do OpenRouter
BASE = Path(__file__).resolve().parent.parent
load_dotenv(BASE / ".env")

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODELO = os.getenv("OPENROUTER_MODEL", "openrouter/free")

if not API_KEY:
    raise ValueError("Chave do OpenRouter não configurada.")

if MODELO != "openrouter/free" and not MODELO.endswith(":free"):
    raise ValueError("Somente modelos gratuitos são permitidos.")

cliente = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY
)

# Carregar os dados tratados
df = carregar_dados()

# Funções autorizadas
FUNCOES = {
    "receita_total": receita_total,
    "total_pedidos": total_pedidos,
    "ticket_medio": ticket_medio,
    "clientes_unicos": clientes_unicos,
    "taxa_cancelamento": taxa_cancelamento,
    "receita_media_cliente": receita_media_cliente
}

# Ferramentas disponíveis para a IA
FERRAMENTAS = [
    {
        "type": "function",
        "function": {
            "name": nome,
            "description": descricao,
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    }
    for nome, descricao in [
        ("receita_total", "Calcula a receita total dos pedidos concluídos."),
        ("total_pedidos", "Conta quantos pedidos foram concluídos."),
        ("ticket_medio", "Calcula o valor médio por pedido concluído."),
        ("clientes_unicos", "Conta os clientes únicos com pedidos concluídos."),
        ("taxa_cancelamento", "Calcula a porcentagem de pedidos cancelados sobre todos os pedidos."),
        ("receita_media_cliente", "Calcula a receita média por cliente com pedido concluído.")
    ]
]


def perguntar(pergunta):
    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é o Data Pilot, assistente de análise de vendas. "
                "Responda em português brasileiro. "
                "Para responder perguntas sobre indicadores, "
                "utilize obrigatoriamente as ferramentas disponíveis. "
                "Nunca invente números. "
                "Use apenas os resultados calculados pelo Python."
            )
        },
        {
            "role": "user",
            "content": pergunta
        }
    ]

    resposta = cliente.chat.completions.create(
        model=MODELO,
        messages=mensagens,
        tools=FERRAMENTAS,
        tool_choice="auto"
    )

    mensagem = resposta.choices[0].message
    
    if mensagem.tool_calls:
        for chamada in mensagem.tool_calls:
            print("Ferramenta chamada:", chamada.function.name)
    else:
        print("ATENÇÃO: nenhuma ferramenta foi chamada.")


    if not mensagem.tool_calls:
        return (
            mensagem.content
            or "Não foi possível identificar uma ferramenta para responder."
        )

    mensagens.append(mensagem.model_dump(exclude_none=True))

    for chamada in mensagem.tool_calls:
        nome = chamada.function.name

        if nome not in FUNCOES:
            resultado = {"erro": "Ferramenta não autorizada."}
        else:
            resultado = {
                "valor": FUNCOES[nome](df)
            }

        mensagens.append({
            "role": "tool",
            "tool_call_id": chamada.id,
            "content": json.dumps(resultado, ensure_ascii=False)
        })

    resposta_final = cliente.chat.completions.create(
        model=MODELO,
        messages=mensagens
    )

    return (
        resposta_final.choices[0].message.content
        or "Não foi possível gerar a resposta."
    )


if __name__ == "__main__":
    pergunta = input("Pergunte ao Data Pilot: ")
    print(perguntar(pergunta))