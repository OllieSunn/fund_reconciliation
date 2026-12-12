import csv
import tkinter as tk
from tkinter import filedialog, messagebox

from checks import reconcile


def choose_file():
    name = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if not name:
        return
    result.delete("1.0", "end")
    try:
        with open(name, encoding="utf-8-sig") as source:
            checks = reconcile(csv.DictReader(source))
    except (OSError, ValueError, KeyError, AttributeError, csv.Error) as error:
        messagebox.showerror("Check input", str(error))
        return
    for fund, source, expected, actual, gap, ids in checks:
        result.insert("end", f"{fund}   {gap:+,} GBP   |   {source} vs {ids}\n")


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Fictional fund review")
    tk.Button(root, text="Open example CSV · £100,000 control", command=choose_file).pack(
        pady=10
    )
    result = tk.Text(root, width=56, height=12)
    result.pack(padx=12, pady=10)
    root.mainloop()
