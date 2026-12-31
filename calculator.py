import tkinter as tk
from tkinter import messagebox
import ast
import operator

# ماشین حساب ساده با رابط گرافیکی Tkinter

_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

def calculate_expression(expression):
    """محاسبه امن عبارت‌های ریاضیِ پشتیبانی‌شده."""
    tree = ast.parse(expression, mode="eval")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
            left = evaluate(node.left)
            right = evaluate(node.right)
            return _OPERATORS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
            return _OPERATORS[type(node.op)](evaluate(node.operand))
        raise ValueError("عبارت نامعتبر است")

    return evaluate(tree)


class Calculator:
    def __init__(self, root):
        self.root = root
        root.title("ماشین حساب")
        root.geometry("340x460")
        root.resizable(False, False)
        root.configure(bg="#20242b")

        self.expression = tk.StringVar()

        display = tk.Entry(
            root, textvariable=self.expression, font=("Arial", 24),
            justify="right", bd=0, relief="flat",
            bg="#303640", fg="white", insertbackground="white"
        )
        display.pack(fill="x", padx=16, pady=(20, 14), ipady=18)
        display.focus_set()

        buttons = [
            ["C", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["±", "0", ".", "="],
        ]

        for row in buttons:
            frame = tk.Frame(root, bg="#20242b")
            frame.pack(expand=True, fill="both", padx=12, pady=4)
            for label in row:
                color = "#f0a43a" if label in ("÷", "×", "−", "+", "=") else "#3a424e"
                if label == "C":
                    color = "#b84b4b"
                button = tk.Button(
                    frame, text=label, font=("Arial", 17, "bold"),
                    bg=color, fg="white", activebackground="#596575",
                    activeforeground="white", bd=0,
                    command=lambda value=label: self.press(value)
                )
                button.pack(side="left", expand=True, fill="both", padx=4, pady=3)

        root.bind("<Return>", lambda event: self.press("="))
        root.bind("<Escape>", lambda event: self.press("C"))

    def press(self, key):
        current = self.expression.get()

        if key == "C":
            self.expression.set("")
        elif key == "⌫":
            self.expression.set(current[:-1])
        elif key == "=":
            try:
                expr = current.replace("×", "*").replace("÷", "/").replace("−", "-")
                result = calculate_expression(expr)
                self.expression.set(str(result))
            except ZeroDivisionError:
                messagebox.showerror("خطا", "تقسیم بر صفر امکان‌پذیر نیست.")
            except Exception:
                messagebox.showerror("خطا", "عبارت واردشده معتبر نیست.")
        elif key == "±":
            if current:
                try:
                    self.expression.set(str(-float(current)))
                except ValueError:
                    self.expression.set("-(" + current + ")")
        else:
            self.expression.set(current + key)


if __name__ == "__main__":
    window = tk.Tk()
    Calculator(window)
    window.mainloop()
