# ui.py
# Vibrant Dashboard UI for Compliance Summarizer (LSA only)

import tkinter as tk
from tkinter import filedialog, scrolledtext
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

# --- Summarization logic (LSA only) ---
def get_summary(file_path, sentence_count=5):
    parser = PlaintextParser.from_file(file_path, Tokenizer("english"))
    summarizer = LsaSummarizer()
    summary = summarizer(parser.document, sentence_count)
    return [str(sentence) for sentence in summary]

# --- UI Functions ---
def run_summary():
    file_path = filedialog.askopenfilename(
        title="Select Policy File",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        summary_lines = get_summary(file_path, 5)
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "📊 --- Compliance Summary (LSA) --- 📊\n\n")
        for i, line in enumerate(summary_lines, 1):
            output_box.insert(tk.END, f"{i}. {line}\n")
        status_var.set("✅ Summary generated successfully!")

def on_enter(e):
    select_button['background'] = "#FF1493"   # Hot pink hover
def on_leave(e):
    select_button['background'] = "#FF69B4"   # Light pink default

# --- Tkinter Dashboard Setup ---
root = tk.Tk()
root.title("Compliance Summarizer Dashboard")
root.geometry("1000x700")
root.configure(bg="#1E1E2F")  # Deep purple background

# Header Frame
header_frame = tk.Frame(root, bg="#6A0DAD")  # Rich purple
header_frame.pack(fill="x", pady=15)

header_label = tk.Label(header_frame, text="Compliance Summarizer Dashboard",
                        font=("Helvetica", 26, "bold"),
                        fg="#00FFFF", bg="#6A0DAD")  # Cyan text
header_label.pack(pady=10)

# Control Frame
control_frame = tk.Frame(root, bg="#1E1E2F")
control_frame.pack(pady=10)

select_button = tk.Button(control_frame, text="📂 Select Policy File",
                          command=run_summary,
                          font=("Helvetica", 14, "bold"),
                          bg="#FF69B4", fg="white",
                          activeforeground="white", relief="flat", padx=20, pady=10)
select_button.pack()
select_button.bind("<Enter>", on_enter)
select_button.bind("<Leave>", on_leave)

# Output Frame
output_frame = tk.LabelFrame(root, text="Summary Output",
                             font=("Helvetica", 14, "bold"),
                             fg="#FFD700", bg="#1E1E2F", labelanchor="n")  # Gold label
output_frame.pack(fill="both", expand=True, padx=20, pady=20)

output_box = scrolledtext.ScrolledText(output_frame, width=110, height=25,
                                       font=("Consolas", 11),
                                       bg="#F0F8FF", fg="#000000",  # Light background, black text
                                       insertbackground="black", wrap="word")
output_box.pack(fill="both", expand=True, padx=10, pady=10)

# Status Bar
status_var = tk.StringVar()
status_var.set("Ready")
status_bar = tk.Label(root, textvariable=status_var,
                      font=("Helvetica", 10),
                      fg="#FFFFFF", bg="#6A0DAD", anchor="w")
status_bar.pack(side="bottom", fill="x")

root.mainloop()
