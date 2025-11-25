print("Hello, World!")
import google.generativeai as genai
import sys

try:
    api_key = "AIzaSyAoD16MzFXA_mMGfYZloxGbNi9KRHYEqFg"
    genai.configure(api_key=api_key)
except Exception as e:

    print(f"Erro ao configurar o SDK do Gemini: {e}")
    sys.exit
    exit()
print("Inicializando Modelo...")
try:
    model = genai.GenerativeModel(model_name= 'gemini-2.5-flash')
except Exception as e:
    print(f"Erro ao iniciar o modelo: {e}")
print("Gerando Conteúdo...")
response = model.generate_content (input("Qual sua pergunta?"))

print("\n Resposta do Gemini ---")
print(response.text)
print("-------------------------")
