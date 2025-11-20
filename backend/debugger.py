
from .ollama_interface import get_model_response

def debug_code(code: str, model="phi3:mini"):
    prompt = (
        "Return only the corrected version of the following code, rewritten line-by-line. "
        "Do not include any explanation, comments, or additional text.\n\n"
        f"{code}\n"
    )
    return get_model_response(prompt, model)


