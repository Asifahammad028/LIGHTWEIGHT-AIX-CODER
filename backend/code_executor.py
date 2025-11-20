import subprocess
import tempfile
import os

def run_code(code, lang):
    try:
        with tempfile.TemporaryDirectory() as tmpdirname:
            file_map = {
                "python": ("script.py", ["python", "script.py"]),
                "js": ("script.js", ["node", "script.js"]),
                "java": ("Main.java", ["javac", "Main.java", "&&", "java", "Main"]),
                "cpp": ("main.cpp", ["g++", "main.cpp", "-o", "main.exe", "&&", "./main.exe"]),
                "c": ("main.c", ["gcc", "main.c", "-o", "main.exe", "&&", "./main.exe"]),  # Added C language support
                "sql": ("script.sql", ["sqlite3", ":memory:"]),
                "go": ("main.go", ["go", "run", "main.go"])
            }

            if lang not in file_map:
                return f"Unsupported language: {lang}"

            file_name, command = file_map[lang]
            file_path = os.path.join(tmpdirname, file_name)

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(code)

            # Special handling for SQLite
            if lang == "sql":
                result = subprocess.run(
                    command, input=code.encode(), capture_output=True, text=True
                )
            elif "&&" in command:
                # Chain commands for Java/C/C++ builds
                result = subprocess.run(" ".join(command), cwd=tmpdirname,
                                        capture_output=True, shell=True, text=True)
            else:
                result = subprocess.run(command, cwd=tmpdirname,
                                        capture_output=True, text=True)

            output = result.stdout.strip()
            error = result.stderr.strip()

            if result.returncode != 0:
                return f"❌ Error:\n{error or 'Unknown error occurred.'}"
            return f"✅ Output:\n{output or 'No output'}"
    except Exception as e:
        return f"⚠️ Exception occurred: {str(e)}"