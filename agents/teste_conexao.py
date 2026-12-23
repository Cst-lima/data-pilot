import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Carregar configurações
BASE = Path(__file__).resolve().parent.parent
load_dotenv(BASE / ".env")

chave = os.getenv("OPENROUTER_API_KEY")
modelo = os.getenv("OPENROUTER_MODEL", "openrouter/free")

if not chave:
    raise ValueError("Chave do OpenRouter não encontrada no .env")

if modelo != "openrouter/free":
    raise ValueError("Use apenas o modelo gratuito openrouter/free")

# Configurar cliente
cliente = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=chave
)

# Testar conexão
try:
    resposta = cliente.chat.completions.create(
        model=modelo,
        messages=[
            {
                "role": "user",
                "content": "Responda apenas: Conexão realizada com sucesso!"
            }
        ],
        max_tokens=50
    )

    print("Modelo utilizado:", resposta.model)
    print("Resposta completa:")
    print(resposta.model_dump_json(indent=2))

except Exception as erro:
    print(f"Erro na conexão: {erro}")
