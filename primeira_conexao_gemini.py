import os
from google import genai

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    api_key = input("Digite sua GEMINI_API_KEY: ")

client = genai.Client(api_key=api_key)

# 2. Faz a chamada oficial para o modelo de última geração do Google
print("Enviando pergunta para a Inteligência Artificial...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Olá! Me dê 3 conselhos brutais e realistas para um jovem de 15 anos que quer se tornar Staff AI Engineer aos 25 anos."
)

# 3. Imprime a resposta no terminal!
print("\n--- RESPOSTA DA IA ---")
print(response.text)

