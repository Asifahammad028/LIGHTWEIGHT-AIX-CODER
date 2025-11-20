from .ollama_interface import get_model_response

def debug_code(code: str, model="phi3"):
    prompt = f"Debug the following code and suggest fixes:\n\n{code}"
    return get_model_response(prompt, model)