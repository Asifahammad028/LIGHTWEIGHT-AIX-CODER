from langchain.llms import Ollama

def get_model_response(prompt: str, model_name: str = "codellama:7b-instruct") -> str:
    llm = Ollama(model=model_name)
    return llm.invoke(prompt)