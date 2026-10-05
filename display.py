import tkinter as tk
import ast, operator as op

_BIN_OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
}
_UNARY_OPS = {ast.UAdd: op.pos, ast.USub: op.neg}

def _eval(node):
    if isinstance(node, ast.BinOp):
        left = _eval(node.left)
        right = _eval(node.right)
        return _BIN_OPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp):
        return _UNARY_OPS[type(node.op)](_eval(node.operand))
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
    if hasattr(ast, "Num") and isinstance(node, ast.Num):  # older fallback
        return node.n
    raise ValueError("Why are you gay")

def safe_eval(expr: str):
    parsed = ast.parse(expr, mode="eval")
    return _eval(parsed.body)

def calculate():
    try:
        expr = problem_var.get()
        result = safe_eval(expr.replace("×", "*").replace("÷", "/"))
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        result_var.set(str(result))
    except Exception:
        result_var.set("You is a Bitch")

def on_click(ch):
    problem_var.set(problem_var.get() + ch)

def clear():
    problem_var.set("")
    result_var.set("")

def backspace():
    problem_var.set(problem_var.get()[:-1])

root = tk.Tk()
root.title("Shallculator")
root.geometry("320x460")

# Top display = problem
problem_var = tk.StringVar()
problem_display = tk.Label(root, textvariable=problem_var, font=("Arial", 18), anchor="e", bg="white")
problem_display.pack(fill="both", ipadx=8, ipady=8, padx=8, pady=(8,2))

# Bottom display = result
result_var = tk.StringVar()
result_display = tk.Label(root, textvariable=result_var, font=("Arial", 28, "bold"), anchor="e", bg="white", fg="blue")
result_display.pack(fill="both", ipadx=8, ipady=12, padx=8, pady=(2,8))

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(expand=True, fill="both")

buttons = [
    ["C", "←", "(", ")"],
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == "=":
            btn = tk.Button(button_frame, text=char, font=("Arial", 18), command=calculate)
        elif char == "C":
            btn = tk.Button(button_frame, text=char, font=("Arial", 18), command=clear)
        elif char == "←":
            btn = tk.Button(button_frame, text=char, font=("Arial", 18), command=backspace)
        else:
            btn = tk.Button(button_frame, text=char, font=("Arial", 18),
                            command=lambda ch=char: on_click(ch))
        btn.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)

for i in range(4):
    button_frame.columnconfigure(i, weight=1)
for i in range(len(buttons)):
    button_frame.rowconfigure(i, weight=1)

root.mainloop()
