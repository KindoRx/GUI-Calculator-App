import tkinter as tk

root = tk.Tk()
memory = 0
root.title("Calculator")
root.geometry("340x500")
root.configure(bg="#1e1e1e")

#Display
display = tk.Entry(
    root,
    font=("Arial", 24),
    bg="#2d2d2d",
    fg="white",
    insertbackground="white",
    bd=0,
    justify="right"
)
display.pack(fill="x", padx=10, pady=10, ipady=15)

memory_label = tk.Label(
    root,
    text="",
    bg="#1e1e1e",
    fg="#4caf50",
    font=("Arial", 10)
)
memory_label.pack()

#Functions
def click(value):
    current = display.get()

    if value == "=":
        calculate()
        return
    if value == "+/-":
        if current.startswith("-"):
            display.delete(0,tk.END)
            display.insert(0, current[1:])
        else:
            display.delete(0, tk.END)
            display.insert(0, "-" + current)
        return
    
    if value == "%":
        try:
            result = float(current) / 100
            display.delete(0, tk.END)
            display.insert(0, result)
        except:
            display.delete(0, tk.END)
            display.insert(0, "Error")
        return
    
    operators = "+-*/"

    #block double operators
    if current and current[-1] in operators and value in operators:
        return
    
    #Block multiple decimals
    if value == ".":
        last_number = ""

        for char in reversed(current):
            if char in operators:
                break
            last_number = char + last_number

        if "." in last_number:
            return
        
    display.delete(0, tk.END)
    display.insert(0, current + str(value))
    
def memory_add():
    global memory
    try:
        memory = float(display.get())
        memory_label.config(text="Memory Stored")
    except:
        memory = 0
        memory_label.config(text="")

def memory_recall():
    display.delete(0, tk.END)
    display.insert(0, str(memory))

def memory_clear():
    global memory
    memory = 0
    memory_label.config(text="")    

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

#Buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+",
    "%", "+/-"
]

#Frames
buttons_frame = tk.Frame(root, bg="#1e1e1e")
buttons_frame.pack(fill="both", expand=True, padx=10, pady=10)

for row in range(5):
    buttons_frame.rowconfigure(row, weight=1)

for col in range(4):
    buttons_frame.columnconfigure(col, weight=1)

for i, btn in enumerate(buttons):
    row = i // 4
    col = i % 4

    button = tk.Button(
        buttons_frame,
        text=btn,
        font=("Arial", 18),
        height=2,
        bg="#3a3a3a",
        fg="white",
        bd=0,
        command=lambda b=btn: click(b)
    )
    button.grid(
        row=row,
        column=col,
        padx=5,
        pady=5,
        sticky="nsew"
    )

memory_frame = tk.Frame(root, bg="#1e1e1e")
memory_frame.pack(fill="x", padx=10, pady=5)

m_plus = tk.Button(
    memory_frame,
    text="M+",
    command=memory_add,
    bg="#3a3a3a",
    fg="white",
    bd=0
)
m_plus.pack(side="left", expand=True, fill="x", padx=2)

mr_btn = tk.Button(
    memory_frame,
    text="MR",
    command=memory_recall,
    bg="#3a3a3a",
    fg="white",
    bd=0
)
mr_btn.pack(side="left", expand=True, fill="x", padx=2)

mc_btn = tk.Button(
    memory_frame,
    text="MC",
     command=memory_clear,
     bg="#3a3a3a",
     fg="white",
     bd=0
)
mc_btn.pack(side="left", expand=True, fill="x", padx=2)
clear_btn = tk.Button(
    root,
    text="Clear",
    font=("Arial", 14),
    bg="#ff4d4d",
    fg="white",
    bd=0,
    command=lambda: display.delete(0, tk.END)
)

back_btn = tk.Button(
    root,
    text="⌫",
    font=("Arial", 14),
    bg="#ff944d",
    fg="white",
    bd=0,
    command=backspace
)
back_btn.pack(fill="x", padx=10, pady=5)
clear_btn.pack(fill="x", padx=10, pady=5)
root.bind("1", lambda event: click("1"))
root.bind("2", lambda event: click("2"))
root.bind("3", lambda event: click("3"))
root.bind("4", lambda event: click("4"))
root.bind("5", lambda event: click("5"))
root.bind("6", lambda event: click("6"))
root.bind("7", lambda event: click("7"))
root.bind("8", lambda event: click("8"))
root.bind("9", lambda event: click("9"))
root.bind("0", lambda event: click("0"))

root.bind("+", lambda event: click("+"))
root.bind("-", lambda event: click("-"))
root.bind("*", lambda event: click("*"))
root.bind("/", lambda event: click("/"))
root.bind(".", lambda event: click("."))

root.bind("<Return>", lambda event: calculate())
root.bind("<BackSpace>", lambda event: backspace())
root.bind("<Escape>", lambda event: display.delete(0, tk.END))
root.mainloop()