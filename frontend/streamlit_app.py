
#2
import os
import sys
import zipfile
import time
import gc
import streamlit as st

# Path correction
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.ollama_interface import get_model_response
from backend.code_executor import run_code
from backend.debugger import debug_code
from backend.file_handler import handle_file_upload
from backend.voice_input import transcribe_voice
from backend.chat_history import save_chat_history

st.set_page_config(layout="wide", page_title="Multilingual Code Assistant")

# --- Time Analysis Helpers ---
def measure_compile_time(code_snippet: str) -> float:
    gc.collect()
    start = time.perf_counter()
    try:
        compile(code_snippet, '<string>', 'exec')
    except SyntaxError:
        return -1
    end = time.perf_counter()
    return end - start

def analyze_time_complexity(code_snippet: str) -> tuple[str, float]:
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
    return response.strip(), end - start

# --- Chat History ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.title("🧠 Lightweight aiXcoder")

# --- Prompt + Voice Input ---
col1 = st.columns([4])[0]
with col1:
    prompt = st.text_area("Enter your prompt or code", value=st.session_state.get("uploaded_code", ""))

# --- Language Select ---
lang = st.selectbox("Select Language", ["Python", "JavaScript", "Java", "C", "C++", "SQL", "Go"])
lang_map = {
    "Python": "python",
    "JavaScript": "javascript",
    "Java": "java",
    "C": "c",
    "C++": "cpp",
    "SQL": "sql",
    "Go": "go"
}
selected_lang = lang_map.get(lang, lang.lower())

# --- Generate Code / Voice Input ---
col_gen, col_voc = st.columns([3.3, 3.0])

with col_gen:
    if st.button("🚀 Generate Code") and prompt:
        try:
            model = "phi3:mini"
            final_prompt = f"Write the following code in {lang}:\n{prompt}"
            response = get_model_response(final_prompt, model)
            st.session_state.chat_history.append({"prompt": prompt, "response": response})
            save_chat_history(st.session_state.chat_history)
            with st.expander("Generated Code", expanded=True):
                st.code(response, language=selected_lang)
        except Exception as e:
            st.error(f"Generation error: {e}")

with col_voc:
    if "listening" not in st.session_state:
     st.session_state["listening"] = False

# Voice Input Button Area
with col_voc:
    if st.button("🎤 Start Listening"):
        st.session_state["listening"] = True
        with st.spinner("🟢 Listening... Speak now."):
            try:
                transcribed = transcribe_voice(show_logs=False)
                if transcribed and not transcribed.startswith("❌"):
                    st.session_state["transcribed_text"] = transcribed
                    st.session_state["uploaded_code"] = transcribed
                    st.success("✅ Voice input captured.")
                else:
                    st.warning(transcribed if transcribed else "⚠️ No speech detected.")
            except Exception as e:
                st.error(f"Voice error: {e}")
        st.session_state["listening"] = False

# Auto-populate the prompt box with transcribed voice input (if available)
if "transcribed_text" in st.session_state and not prompt:
    prompt = st.session_state["transcribed_text"]

# --- File Upload ---
uploaded_file = st.file_uploader("Upload a file (zip/py/java/etc)", type=[ "py", "js", "java", "sql", "cpp", "go"])
if uploaded_file:
    try:
        handle_file_upload(uploaded_file)
        file_path = os.path.join("temp_uploads", uploaded_file.name)

        if uploaded_file.name.endswith(".zip"):
            with zipfile.ZipFile(uploaded_file, "r") as zip_ref:
                zip_ref.extractall("temp_uploads/unzipped")
                supported_exts = {
                    "python": ".py", "javascript": ".js", "java": ".java", "c": ".c",
                    "cpp": ".cpp", "sql": ".sql", "go": ".go", "text": ".txt"
                }
                code_file = None
                for file in zip_ref.namelist():
                    if file.endswith(supported_exts[selected_lang]):
                        code_file = os.path.join("temp_uploads/unzipped", file)
                        break
                if code_file:
                    with open(code_file, "r", encoding="utf-8") as f:
                        file_code = f.read()
                    st.session_state["uploaded_code"] = file_code
                    st.success(f"Loaded code from ZIP: {os.path.basename(code_file)}")
                else:
                    st.warning(f"No supported `{selected_lang}` code file found in ZIP.")
        else:
            with open(file_path, "r", encoding="utf-8") as f:
                file_code = f.read()
            st.session_state["uploaded_code"] = file_code
            st.success(f"Loaded file: {uploaded_file.name}")
    except Exception as e:
        st.error(f"Upload failed: {e}")

# --- Active Code ---
active_code = st.session_state.get("uploaded_code", prompt)

# --- Buttons Layout ---
col_run, col_debug, col_comp = st.columns([2.3, 2.3, 2.1])

# Run Code
with col_run:
    if st.button("▶ Run Code") and active_code:
        try:
            result = run_code(active_code, selected_lang)
            with st.expander("Execution Output", expanded=True):
                st.text_area("Output", result, height=300, label_visibility="collapsed")
        except Exception as e:
            st.error(f"Run error: {e}")

# Debug Code
with col_debug:
    if st.button("🪲 Debug Code") and active_code:
        try:
            debug_output = debug_code(active_code)
            with st.expander("Debug Output", expanded=True):
                st.text(debug_output)
        except Exception as e:
            st.error(f"Debug error: {e}")

# Analyze Complexity
with col_comp:
    if st.button("⏱ Analyze Complexity") and active_code:
        try:
            compile_time = measure_compile_time(active_code)
            if compile_time == -1:
                st.error("❌ Compilation failed due to a syntax error.")
            else:
                complexity, inference_time = analyze_time_complexity(active_code)
                with st.expander("📊 Time & Complexity Analysis", expanded=True):
                    st.markdown(f"**✅ Compile Time:** `{compile_time:.6f}` seconds")
                    st.markdown(f"**📤 Inference Time:** `{inference_time:.4f}` seconds")
                    st.markdown(f"**⏳ Time Complexity:** `{complexity}`")
        except Exception as e:
            st.error(f"Analysis error: {e}")

# --- Sidebar Chat History ---
st.sidebar.header("Chat History")
if st.sidebar.button("Clear Chat"):
    st.session_state.chat_history.clear()
if st.sidebar.button("Clear Uploaded Code"):
    st.session_state.pop("uploaded_code", None)

for i, chat in enumerate(st.session_state.chat_history):
    st.sidebar.write(f"📝 Prompt {i+1}:\n{chat['prompt']}")

