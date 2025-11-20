

import os
import zipfile
from tempfile import TemporaryDirectory

ALLOWED_EXTENSIONS = {"py", "js", "java", "cpp", "c", "txt", "sql", "go", "hpp"}

def handle_file_upload(uploaded_file):
    uploaded_filenames = []
    extracted_code = ""

    os.makedirs("temp_uploads", exist_ok=True)

    def read_and_append_file(file_path, file_name):
        nonlocal extracted_code
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                code = f.read()
                extracted_code += f"\n\n# File: {file_name}\n{code}"
                uploaded_filenames.append(file_name)
        except Exception as e:
            print(f"Error reading {file_name}: {e}")

    # Handle ZIP files
    if uploaded_file.name.endswith(".zip"):
        with TemporaryDirectory() as tmpdir:
            with zipfile.ZipFile(uploaded_file, 'r') as zip_ref:
                zip_ref.extractall(tmpdir)
                for root, _, files in os.walk(tmpdir):
                    for file in files:
                        ext = file.split(".")[-1].lower()
                        if ext in ALLOWED_EXTENSIONS:
                            file_path = os.path.join(root, file)
                            read_and_append_file(file_path, file)
    else:
        # Handle single code file
        ext = uploaded_file.name.split(".")[-1].lower()
        if ext in ALLOWED_EXTENSIONS:
            save_path = os.path.join("temp_uploads", uploaded_file.name)
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            read_and_append_file(save_path, uploaded_file.name)

    return uploaded_filenames, extracted_code
