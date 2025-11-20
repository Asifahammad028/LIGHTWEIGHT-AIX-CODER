# import streamlit as st
# from backend.ollama_interface import get_model_response
# from backend.code_executor import run_code
# from backend.debugger import debug_code
# from backend.time_complexity import analyze_time_complexity
# from backend.file_handler import handle_file_upload
# from backend.voice_input import transcribe_voice
# from backend.chat_history import save_chat_history

# st.set_page_config(layout="wide", page_title="Multilingual Code Assistant")

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# st.sidebar.header("Chat History")
# if st.sidebar.button("Clear Chat"):
#     st.session_state.chat_history.clear()

# for i, chat in enumerate(st.session_state.chat_history):
#     st.sidebar.write(f"**Prompt {i+1}:** {chat['prompt']}")

# st.title("🧠 Multilingual Code Assistant")

# prompt = st.text_area("Enter your prompt or code")
# lang = st.selectbox("Select language", ["python", "js", "java", "cpp", "sql", "go"])
# uploaded_file = st.file_uploader("Upload file(s) (zip supported)", type=["zip", "py", "js", "java", "sql", "cpp", "txt", "go"])

# if uploaded_file:
#     handle_file_upload(uploaded_file)
#     st.success("File uploaded successfully!")

# if st.button("Voice Input"):
#     transcribed = transcribe_voice()
#     if transcribed:
#         st.success("Voice captured successfully!")
#         prompt = transcribed
#         st.text_area("Transcribed Input", value=prompt, height=100)

# if st.button("Generate Code") and prompt:
#     model = "codellama:7b-instruct"
#     response = get_model_response(prompt, model)
#     st.session_state.chat_history.append({"prompt": prompt, "response": response})
#     save_chat_history(st.session_state.chat_history)
#     st.code(response, language=lang)

# if st.button("Run Code") and prompt:
#     result = run_code(prompt, lang)
#     st.text_area("Execution Output", result, height=300)

# if st.button("Debug Code") and prompt:
#     st.text(debug_code(prompt))

# if st.button("Analyze Complexity") and prompt:
#     st.text(analyze_time_complexity(prompt))
# import sys
# import os
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# import re
# import streamlit as st
# from backend.ollama_interface import get_model_response
# from backend.code_executor import run_code
# from backend.debugger import debug_code
# from backend.time_complexity import analyze_time_complexity
# from backend.file_handler import handle_file_upload
# from backend.voice_input import transcribe_voice
# from backend.chat_history import save_chat_history

# st.set_page_config(layout="wide", page_title="Multilingual Code Assistant")

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# st.sidebar.header("Chat History")
# if st.sidebar.button("Clear Chat"):
#     st.session_state.chat_history.clear()

# for i, chat in enumerate(st.session_state.chat_history):
#     st.sidebar.write(f"**Prompt {i+1}:** {chat['prompt']}")

# st.title("🧠 Multilingual Code Assistant")

# prompt = st.text_area("Enter your prompt or code")
# lang = st.selectbox("Select language", ["python", "js", "java", "cpp", "sql", "go"])
# uploaded_file = st.file_uploader("Upload file(s) (zip supported)", type=["zip", "py", "js", "java", "sql", "cpp", "txt", "go"])

# if uploaded_file:
#     handle_file_upload(uploaded_file)
#     st.success("File uploaded successfully!")

# if st.button("Voice Input"):
#     transcribed = transcribe_voice()
#     if transcribed:
#         st.success("Voice captured successfully!")
#         prompt = transcribed
#         st.text_area("Transcribed Input", value=prompt, height=100)

# if st.button("Generate Code") and prompt:
#     model = "codellama:7b-instruct"
#     response = get_model_response(prompt, model)
#     st.session_state.chat_history.append({"prompt": prompt, "response": response})
#     save_chat_history(st.session_state.chat_history)
#     st.code(response, language=lang)

# if st.button("Run Code") and prompt:
#     result = run_code(prompt, lang)
#     st.text_area("Execution Output", result, height=300)

# if st.button("Debug Code") and prompt:
#     st.text(debug_code(prompt))

# if st.button("Analyze Complexity") and prompt:
#     st.text(analyze_time_complexity(prompt))
# import sys
# import os
# import re
# import streamlit as st
# from backend.ollama_interface import get_model_response
# from backend.code_executor import run_code
# from backend.debugger import debug_code
# from backend.time_complexity import analyze_time_complexity
# from backend.file_handler import handle_file_upload
# from backend.voice_input import transcribe_voice
# from backend.chat_history import save_chat_history

# # Ensure backend modules are discoverable
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# st.set_page_config(layout="wide", page_title="Multilingual Code Assistant")

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# st.sidebar.header("Chat History")
# if st.sidebar.button("Clear Chat"):
#     st.session_state.chat_history.clear()

# for i, chat in enumerate(st.session_state.chat_history):
#     st.sidebar.write(f"**Prompt {i+1}:** {chat['prompt']}")

# st.title("🧠 Multilingual Code Assistant")

# prompt = st.text_area("Enter your prompt or code")
# lang = st.selectbox("Select language", ["python", "js", "java", "cpp", "sql", "go"])
# uploaded_file = st.file_uploader("Upload file(s) (zip supported)", type=["zip", "py", "js", "java", "sql", "cpp", "txt", "go"])

# if uploaded_file:
#     handle_file_upload(uploaded_file)
#     st.success("File uploaded successfully!")

# if st.button("Voice Input"):
#     transcribed = transcribe_voice()
#     if transcribed:
#         st.success("Voice captured successfully!")
#         prompt = transcribed
#         st.text_area("Transcribed Input", value=prompt, height=100)

# if st.button("Generate Code") and prompt:
#     model = "codellama:7b-instruct"
#     response = get_model_response(prompt, model)
#     st.session_state.chat_history.append({"prompt": prompt, "response": response})
#     save_chat_history(st.session_state.chat_history)
#     st.code(response, language=lang)

# if st.button("Run Code") and prompt:
#     # Only run if the prompt looks like code, not a natural language instruction
#     if re.search(r"\bdef\b|\bprint\b|;", prompt) or prompt.strip().startswith(("for", "while", "if", "class")):
#         result = run_code(prompt, lang)
#         st.text_area("Execution Output", result, height=300)
#     else:
#         st.warning("Please enter valid code to execute, not a natural language instruction.")

# if st.button("Debug Code") and prompt:
#     st.text(debug_code(prompt))

# if st.button("Analyze Complexity") and prompt:
#     st.text(analyze_time_complexity(prompt))
# import sys
# import os
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# # import re
# # import streamlit as st
# # from backend.ollama_interface import get_model_response
# # from backend.code_executor import run_code
# # from backend.debugger import debug_code
# # from backend.time_complexity import analyze_time_complexity
# # from backend.file_handler import handle_file_upload
# # from backend.voice_input import transcribe_voice
# # from backend.chat_history import save_chat_history

# # # ...rest of your code...

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import re
import streamlit as st
from backend.ollama_interface import get_model_response
from backend.code_executor import run_code
from backend.debugger import debug_code
from backend.time_complexity import analyze_time_complexity
from backend.file_handler import handle_file_upload
from backend.voice_input import transcribe_voice
from backend.chat_history import save_chat_history

st.set_page_config(layout="wide", page_title="Multilingual Code Assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.sidebar.header("Chat History")
if st.sidebar.button("Clear Chat"):
    st.session_state.chat_history.clear()

for i, chat in enumerate(st.session_state.chat_history):
    st.sidebar.write(f"**Prompt {i+1}:** {chat['prompt']}")

st.title("🧠 Multilingual Code Assistant")

prompt = st.text_area("Enter your prompt or code")
lang = st.selectbox("Select language", ["python", "js", "java", "cpp", "sql", "go"])
uploaded_file = st.file_uploader("Upload file(s) (zip supported)", type=["zip", "py", "js", "java", "sql", "cpp", "txt", "go"])

if uploaded_file:
    handle_file_upload(uploaded_file)
    st.success("File uploaded successfully!")

if st.button("Voice Input"):
    transcribed = transcribe_voice()
    if transcribed:
        st.success("Voice captured successfully!")
        prompt = transcribed
        st.text_area("Transcribed Input", value=prompt, height=100)

if st.button("Generate Code") and prompt:
    model = "codellama:7b-instruct"
    response = get_model_response(prompt, model)
    st.session_state.chat_history.append({"prompt": prompt, "response": response})
    save_chat_history(st.session_state.chat_history)
    st.code(response, language=lang)

if st.button("Run Code") and prompt:
    # Only run if the prompt looks like code, not a natural language instruction
    if re.search(r"\bdef\b|\bprint\b|;", prompt) or prompt.strip().startswith(("for", "while", "if", "class")):
        result = run_code(prompt, lang)
        st.text_area("Execution Output", result, height=300)
    else:
        st.warning("Please enter valid code to execute, not a natural language instruction.")

if st.button("Debug Code") and prompt:
    st.text(debug_code(prompt))

if st.button("Analyze Complexity") and prompt:
    st.text(analyze_time_complexity(prompt))