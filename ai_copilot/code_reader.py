import os

def read_codebase(folder_path):
    code_context = ""

    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.endswith((".py", ".js", ".ts", ".html", ".css")):
                try:
                    with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                        code_context += f"\n# FILE: {file}\n"
                        code_context += f.read()[:2000]  # limit per file
                except:
                    pass

    return code_context
