

import time
import gc
from backend.ollama_interface import get_model_response

def measure_compile_time(code_snippet: str) -> float:
    """
    Measures the precise compile time of a code snippet using high-resolution timing.

    Args:
        code_snippet (str): The source code to compile.

    Returns:
        float: The compile time in seconds, or -1 if compilation failed.
    """
    gc.collect()  # Clean up before timing
    start = time.perf_counter()
    try:
        compile(code_snippet, '<string>', 'exec')
    except SyntaxError as e:
        return -1
    end = time.perf_counter()
    return end - start


def analyze_time_complexity(code_snippet: str) -> str:
    """
    Sends a code snippet to the phi3:mini model and returns the time complexity
    in asymptotic notation (Big O).

    Args:
        code_snippet (str): The source code.

    Returns:
        str: Time complexity in Big O.
    """
    prompt = f"""
Analyze the time complexity of the following code in asymptotic notation (Big O notation only). 
Only provide the time complexity without explanation.

Code:
{code_snippet}
"""
    model = "phi3:mini"
    start = time.perf_counter()
    response = get_model_response(prompt, model)
    end = time.perf_counter()

    inference_time = end - start
    minutes, seconds = divmod(inference_time, 60)
    print(f"Inference Time: {int(minutes)} minutes {seconds:.4f} seconds")

    return response.strip()


if __name__ == "__main__":
    sample_code = """
def example_function(arr):
    for i in range(len(arr)):
        for j in range(len(arr)):
            print(arr[i], arr[j])
"""

    compile_time = measure_compile_time(sample_code)
    if compile_time != -1:
        min_c, sec_c = divmod(compile_time, 60)
        print(f"Compile Time: {int(min_c)} minutes {sec_c:.6f} seconds")
    else:
        print("Compilation failed.")

    complexity = analyze_time_complexity(sample_code)
    print("Time Complexity:", complexity)

