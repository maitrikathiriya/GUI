import tkinter as tk

# -------------------- Window --------------------
root = tk.Tk()
root.title("Calculator")
root.geometry("360x550")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

expression = ""


# -------------------- Functions --------------------
def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)


def clear():
    global expression
    expression = ""
    display_var.set("0")


def calculate():
    global expression
    try:
        result = str(eval(expression))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")
        expression = ""


# -------------------- Display --------------------
display_var = tk.StringVar()
display_var.set("0")

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Segoe UI", 28),
    bd=0,
    bg="#252526",
    fg="white",
    justify="right"
)
display.pack(fill="x", padx=15, pady=20, ipady=20)


# -------------------- Buttons --------------------
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(expand=True, fill="both", padx=10, pady=10)

buttons = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["+/-", "0", ".", "="]
]

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "=":
            cmd = calculate
            bg = "#4fd1c5"
            fg = "black"

        elif text == "C":
            cmd = clear
            bg = "#3a3a3a"
            fg = "white"

        elif text == "+/-":
            def sign():
                global expression
                if expression.startswith("-"):
                    expression = expression[1:]
                else:
                    expression = "-" + expression
                display_var.set(expression)

            cmd = sign
            bg = "#3a3a3a"
            fg = "white"

        else:
            cmd = lambda t=text: press(t)
            bg = "#333333"
            fg = "white"

        btn = tk.Button(
            frame,
            text=text,
            command=cmd,
            font=("Segoe UI", 18),
            bg=bg,
            fg=fg,
            activebackground="#555555",
            activeforeground="white",
            bd=0
        )

        btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

for i in range(5):
    frame.rowconfigure(i, weight=1)

for i in range(4):
    frame.columnconfigure(i, weight=1)

root.mainloop()



-------------------------------------------------------------------------------------
import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("360x550")
root.configure(bg="#202020")
root.resizable(False, False)

# Display
display = tk.Entry(
    root,
    font=("Arial", 28),
    bg="#202020",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)
display.insert(0, "0")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=15, ipady=20, sticky="nsew")

Button Layout
buttons = [
    ["MC", "MR", "M+", "M-"],
    ["%", "CE", "C", "⌫"],
    ["1/x", "x²", "√x", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["±", "0", ".", "="]
]

for r, row in enumerate(buttons, start=1):
    for c, text in enumerate(row):

        bg = "#2d2d2d"
        fg = "white"

        if text == "=":
            bg = "#00c8c8"
            fg = "black"

        btn = tk.Button(
            root,
            text=text,
            font=("Arial", 16),
            bg=bg,
            fg=fg,
            bd=0,
            activebackground="#444",
            activeforeground="white"
        )
        btn.grid(row=r, column=c, padx=3, pady=3, sticky="nsew", ipadx=10, ipady=18)

# Grid Resize
for i in range(8):
    root.grid_rowconfigure(i, weight=1)

for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()