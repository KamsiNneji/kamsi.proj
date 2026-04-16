import tkinter as tk

root = tk.Tk()
root.title("K/D Calculator")
root.geometry("400x600")
root.resizable(False, False)

entry = tk.Entry(root, width=16, font=('Arial', 24), bd=5, relief='ridge', justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

expression = ""

def press(key):
    global expression
    expression += str(key)
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)

def calculate():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result 
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
        expression = ""

def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('x', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
    ('C', 5, 0)
]

for (text, row, col) in buttons:
    if text == '=':
        btn = tk.Button(root, text=text, width=5, height=2, font=('Arial', 18),
                        command=calculate)
    elif text == 'C':
        btn = tk.Button(root, text=text, width=20, height=2, font=('Arial', 18),
                        command=clear)
        btn.grid(row=row, column=col, columnspan=4, pady=5)
        continue
    else:
        btn = tk.Button(root, text=text, width=5, height=2, font=('Arial', 18),
                        command=lambda t=text: press(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

root.mainloop()
