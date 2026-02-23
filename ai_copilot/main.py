import tkinter as tk
from tkinter import filedialog, scrolledtext
from ai_router import ask_ai, set_mode
from code_reader import read_codebase

code_context = ""
coding_mode = False

# ---------- FUNCTIONS ----------

def load_project():
    global code_context
    folder = filedialog.askdirectory()
    if folder:
        code_context = read_codebase(folder)
        chat_box.insert(tk.END, f"📂 Loaded project: {folder}\n")

def toggle_mode():
    global coding_mode
    coding_mode = not coding_mode

    if coding_mode:
        mode_label.config(text="🧠 CODING MODE (OpenAI)", fg="blue")
    else:
        mode_label.config(text="💻 NORMAL MODE (Hybrid)", fg="green")

def send_prompt():
    user_input = input_box.get()
    input_box.delete(0, tk.END)

    if not user_input:
        return

    chat_box.insert(tk.END, f"You: {user_input}\n")

    full_prompt = f"""
You are an AI coding assistant.
Project context:
{code_context}

User question:
{user_input}
"""

    reply = ask_ai(full_prompt, coding_mode=coding_mode)

    chat_box.insert(tk.END, f"Copilot: {reply}\n\n")
    chat_box.yview(tk.END)

# ---------- UI ----------

root = tk.Tk()
root.title("AI Coding Copilot (Hybrid)")
root.geometry("700x700")

top_frame = tk.Frame(root)
top_frame.pack(pady=5)

load_btn = tk.Button(top_frame, text="Load Project", command=load_project)
load_btn.grid(row=0, column=0, padx=5)

mode_btn = tk.Button(top_frame, text="Toggle Coding Mode", command=toggle_mode)
mode_btn.grid(row=0, column=1, padx=5)

mode_label = tk.Label(root, text="💻 NORMAL MODE (Hybrid)", fg="green")
mode_label.pack()

chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD)
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

input_box = tk.Entry(root, width=80)
input_box.pack(padx=10, pady=5)

send_btn = tk.Button(root, text="Send", command=send_prompt)
send_btn.pack()

root.mainloop()
