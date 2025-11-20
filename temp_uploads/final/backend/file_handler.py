import os
import zipfile

def handle_file_upload(uploaded_file):
    os.makedirs("temp_uploads", exist_ok=True)
    if uploaded_file.name.endswith(".zip"):
        with zipfile.ZipFile(uploaded_file, 'r') as zip_ref:
            zip_ref.extractall("temp_uploads/")
    else:
        with open(f"temp_uploads/{uploaded_file.name}", "wb") as f:
            f.write(uploaded_file.getbuffer())