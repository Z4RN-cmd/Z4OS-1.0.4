
import tkinter as tk

root = tk.Tk()
root.title("Z4 Calculator")
root.geometry("300x400")
bg="#C0C0C0"
# ===== DISPLAY =====
entry = tk.Entry(root, font=("Arial", 20), bd=5, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, ipady=15, padx=10, pady=10)

# ===== FUNCTION =====
def press(num):
    entry.insert(tk.END, num)

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# ===== BUTTON FRAME =====
frame = tk.Frame(root)
frame.pack()

# ===== BUTTONS =====
buttons = [
    ('7','8','9','/'),
    ('4','5','6','*'),
    ('1','2','3','-'),
    ('0','.','=','+')
]

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")
    
    for btn in row:
        action = lambda x=btn: press(x) if x != '=' else equal()
        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 14),
            command=action
        ).pack(side=tk.LEFT, expand=True, fill="both")

# ===== CLEAR BUTTON =====
tk.Button(root, text="Clear", command=clear).pack(fill=tk.BOTH, padx=10, pady=5)

root.mainloop()