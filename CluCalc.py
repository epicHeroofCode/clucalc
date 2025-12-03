import tkinter as tk
from math import sin, cos, tan, log, log10, sqrt, factorial, e, pi, radians

# ----------------------
# Functions
# ----------------------
def click_button(value):
    entry.insert(tk.END, value)

def clear_entry():
    entry.delete(0, tk.END)

def calculate():
    try:
        expr = entry.get()
        expr = expr.replace("π", str(pi))
        expr = expr.replace("e", str(e))
        expr = expr.replace("^", "**")
        expr = expr.replace("ln(", "log(")
        expr = expr.replace("log(", "log10(")
        expr = expr.replace("√", "sqrt")
        result = eval(expr)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def apply_func(func_name):
    try:
        value = float(entry.get())
        if func_name == "sin":
            value = sin(radians(value))
        elif func_name == "cos":
            value = cos(radians(value))
        elif func_name == "tan":
            value = tan(radians(value))
        elif func_name == "sqrt":
            value = sqrt(value)
        elif func_name == "fact":
            if value < 0 or int(value) != value:
                raise ValueError("Factorial only for non-negative integers")
            value = factorial(int(value))
        elif func_name == "even":
            value = "Even" if int(value) % 2 == 0 else "Odd"
        elif func_name == "square":
            value = value ** 2
        elif func_name == "reciprocal":
            if value == 0:
                raise ValueError("Cannot divide by zero")
            value = 1 / value
        elif func_name == "abs":
            value = abs(value)
        elif func_name == "exp":
            value = e ** value
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(value))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def key_press(event):
    if event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        entry.delete(len(entry.get())-1, tk.END)
    elif event.char.isdigit() or event.char in "+-*/.^()%":
        entry.insert(tk.END, event.char)

# ----------------------
# Main Window
# ----------------------
root = tk.Tk()
root.title("CluCalc")
root.geometry("480x650")
root.configure(bg="#f5f5f5")
root.resizable(False, False)
root.bind("<Key>", key_press)

# Entry frame
entry_frame = tk.Frame(root, bg="#f5f5f5")
entry_frame.pack(fill="both", ipadx=8, pady=10, padx=10)

entry = tk.Entry(entry_frame, font=("Arial", 28), borderwidth=0, relief="flat", bg="#f5f5f5", justify="right")
entry.pack(fill="both")

# Buttons frame
buttons_frame = tk.Frame(root, bg="#f5f5f5")
buttons_frame.pack(expand=True, fill="both")

# ----------------------
# Button Definitions
# ----------------------
buttons = [
    ["C", "(", ")", "^"],
    ["π", "e", "sin", "cos"],
    ["tan", "log", "ln", "√"],
    ["!", "Even?", "x²", "1/x"],
    ["abs", "mod", "Exp", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

func_map = {
    "sin":"sin", "cos":"cos", "tan":"tan", "√":"sqrt", 
    "!":"fact", "Even?":"even", "x²":"square", "1/x":"reciprocal",
    "abs":"abs", "Exp":"exp"
}

# Colors
num_color = "#ffffff"
op_color = "#f1a33c"
func_color = "#d6d6d6"
clear_color = "#f28b82"
hover_color = "#e0e0e0"

# ----------------------
# Create Buttons
# ----------------------
def create_button(text, row, col):
    if text == "":
        return
    if text == "=":
        btn = tk.Button(buttons_frame, text=text, bg=op_color, fg="white", font=("Arial", 18),
                        relief="flat", command=calculate)
    elif text == "C":
        btn = tk.Button(buttons_frame, text=text, bg=clear_color, fg="white", font=("Arial", 18),
                        relief="flat", command=clear_entry)
    elif text in func_map:
        btn = tk.Button(buttons_frame, text=text, bg=func_color, fg="black", font=("Arial", 18),
                        relief="flat", command=lambda f=func_map[text]: apply_func(f))
    elif text in ["+", "-", "*", "/", "^", "mod"]:
        btn = tk.Button(buttons_frame, text=text, bg=op_color, fg="white", font=("Arial", 18),
                        relief="flat", command=lambda t=text: click_button("%" if t=="mod" else t))
    else:
        btn = tk.Button(buttons_frame, text=text, bg=num_color, fg="black", font=("Arial", 18),
                        relief="flat", command=lambda t=text: click_button(t))

    btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)

    # Hover effect
    def on_enter(e):
        btn['bg'] = hover_color
    def on_leave(e):
        if text in func_map:
            btn['bg'] = func_color
        elif text in ["+", "-", "*", "/", "^", "mod", "="]:
            btn['bg'] = op_color
        elif text == "C":
            btn['bg'] = clear_color
        else:
            btn['bg'] = num_color

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# Configure grid
for i in range(len(buttons)):
    buttons_frame.grid_rowconfigure(i, weight=1)
for i in range(4):
    buttons_frame.grid_columnconfigure(i, weight=1)

# Create all buttons
for r, row in enumerate(buttons):
    for c, text in enumerate(row):
        create_button(text, r, c)

# ----------------------
# Run App
# ----------------------
root.mainloop()
