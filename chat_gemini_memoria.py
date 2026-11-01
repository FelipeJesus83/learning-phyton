import os
from google import genai

# Carrega a chave de forma segura da variável de ambiente
# (Ou defina no terminal: set GEMINI_API_KEY="sua_chave")
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    # Se não estiver no ambiente, pede pro usuário digitar sem expor no código
    api_key = input("Digite sua GEMINI_API_KEY: ")

client = genai.Client(api_key=api_key)

# Cria sessão de chat com histórico em memória
chat = client.chats.create(model="gemini-3.5-flash-lite")

while True:
    print("\n== Gemini CLI com Memória ==")
    print("1 - Conversar")
    print("2 - Sair")

    try:
        opc = int(input("Escolha: "))
    except ValueError:
        print("Digite apenas números!")
        continue

    if opc == 1:
        pergunta = input("\nVocê: ")
        response = chat.send_message(pergunta)
        print(f"\nGemini: {response.text}")
    elif opc == 2:
        print("Sessão encerrada.")
        break
    else:
        print("Opção inválida!")

