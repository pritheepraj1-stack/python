import tkinter as tk

a = int(input("Enter value A: "))
b = int(input("Enter value B: "))

root = tk.Tk()
root.title("Comparison Result")

label = tk.Label(root, text="Processing...", font=("Arial", 18))
label.pack(padx=30, pady=30)

def show_result():
    label.config(text=f"""
Results:

A < B  : {a < b}
A > B  : {a > b}
A == B : {a == b}
A != B : {a != b}
A >= B : {a >= b}
A <= B : {a <= b}
""")

root.after(3000, show_result)
root.mainloop()
