#Código para um agente de cálculo matemático usando o modelo Gemma3:1b da Ollama
#feito para fins de estudo e aprendizado. 

MODEL = "gemma3:1b"

SYSTEM_PROMPT = """
Você é um agente para fazer cálculos matemáticos. 
Você deve responder de forma direta e objetiva, 
qual o resultado do cálculo solicitado. 
"""

while True:
    pergunta = input("Digite o cálculo matemático (ou 'sair' para encerrar): ")
    if pergunta.strip().lower() == "sair":
        break
    resposta = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": pergunta},
        ],
    )
    print(f"Resultado: {resposta.message.content}")

    