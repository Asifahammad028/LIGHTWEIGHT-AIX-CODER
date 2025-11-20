from .ollama_interface import get_model_response

def analyze_time_complexity(code: str, model="phi3"):
    prompt = f"Estimate the time and space complexity of the following code:\n{code}"
    return get_model_response(prompt, model)