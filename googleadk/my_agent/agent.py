#projeto criado para fins de estudo 
#sistema single agente
#apresenta o modelo, contexto, tool para loop de execução 

import os
from google.adk.models.lite_llm import LiteLlm#importa modelo 
from google.adk.agents.llm_agent import Agent #importa agente adk

#instrução do sistema para dar contexto ao agente 
system_instruction = "Você é um assistente para auxiliar a fazer cálculos. Forneça as respostas de forma clara e exata. Use a ferramenta 'get_calculator' para realizar cálculos matemáticos."

#implementação de uma ferramenta 
def get_calculator(expression: str) -> dict:
    """Retorne o resultado do cálculo feito."""
    try:
        result = eval(expression)
        return {"status": "success", "expression": expression, "result": result}
    except Exception as e:
        return {"status": "error", "expression": expression, "error": str(e)}

# Aponta para o servidor local do Ollama (não precisa de chave)
os.environ["OLLAMA_API_BASE"] = "http://localhost:11434"

#para esquematização 
root_agent = Agent( #agente
    model= LiteLlm(model="ollama_chat/llama3.1:8b"), #definição modelo 
    name='root_agent', #definição nome do agente 
    description="Realiza cálculos matemáticos.", #definição de descrição
    instruction=system_instruction, #instrução e contexto ao agente
    tools=[get_calculator], #uso de ferramenta para objetivo próprio

)

#tool: agente precisa de execução precisa e focada; 
#ordem ao prompt: precisa de contexto com raciocínio sobre a instrução



