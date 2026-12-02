import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Example Window")

label = ttk.Label(root, text="Hello from tkinter")
label.pack(padx=20, pady=10)

button = ttk.Button(root, text="Click me", command=lambda: label.config(text="Button clicked"))
button.pack(padx=20, pady=(0, 20))

root.mainloop()
