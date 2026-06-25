"""Lab 13: Simple Tkinter GUI for CSV preview."""

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd

selected_file: Path | None = None


def choose_file() -> None:
    global selected_file
    path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
    if path:
        selected_file = Path(path)
        file_label.config(text=f"Selected: {selected_file.name}")
        status_label.config(text="Ready to preview.")


def preview_csv() -> None:
    if selected_file is None:
        messagebox.showwarning("No file", "Please choose a CSV file first.")
        return
    try:
        df = pd.read_csv(selected_file)
        columns = ", ".join(df.columns)
        status_label.config(text=f"Rows: {len(df)} | Columns: {len(df.columns)}")
        columns_text.delete("1.0", tk.END)
        columns_text.insert(tk.END, columns)
    except Exception as exc:
        messagebox.showerror("Error", str(exc))


root = tk.Tk()
root.title("AIRCAC Simple CSV Preview Tool")
root.geometry("620x300")

tk.Label(root, text="Choose a CSV file and preview its structure.").pack(pady=10)
tk.Button(root, text="Choose CSV", command=choose_file).pack(pady=5)
file_label = tk.Label(root, text="No file selected")
file_label.pack(pady=5)
tk.Button(root, text="Preview CSV", command=preview_csv).pack(pady=5)
status_label = tk.Label(root, text="Waiting for file.")
status_label.pack(pady=5)
columns_text = tk.Text(root, height=5, width=70)
columns_text.pack(pady=10)

root.mainloop()
