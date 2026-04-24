import tkinter as tk
from tkinter import colorchooser
import time

root = tk.Tk()
root.title("Z4 Paint")
root.geometry("800x600")

canvas = tk.Canvas(root, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

# ===== VAR =====
last_x, last_y = None, None
color = "black"
brush_size = 3
fullscreen = False

# ===== DRAW =====
def start_draw(event):
    global last_x, last_y
    last_x, last_y = event.x, event.y

def draw(event):
    global last_x, last_y
    if last_x and last_y:
        canvas.create_line(
            last_x, last_y,
            event.x, event.y,
            width=brush_size,
            fill=color,
            capstyle=tk.ROUND,
            smooth=True
        )
    last_x, last_y = event.x, event.y

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)

# ===== COLOR =====
def choose_color():
    global color
    c = colorchooser.askcolor()
    if c[1]:
        color = c[1]

# ===== CLEAR =====
def clear_canvas():
    canvas.delete("all")

# ===== SAVE =====
def save_auto():
    filename = f"paint_{int(time.time())}.ps"
    canvas.postscript(file=filename)
    print(f"Saved: {filename}")

# ===== FULLSCREEN =====
def toggle_fullscreen():
    global fullscreen
    fullscreen = not fullscreen
    root.attributes("-fullscreen", fullscreen)

# ===== KEY =====
def handle_key(event):
    if event.keysym.lower() == "s":
        save_auto()
    elif event.keysym == "F11":
        toggle_fullscreen()

root.bind("<Key>", handle_key)
root.focus_set()

# ===== TOOLBAR =====
toolbar = tk.Frame(root, bg="#C0C0C0")
toolbar.pack(fill=tk.X)

tk.Button(toolbar, text="Color", command=choose_color).pack(side=tk.LEFT, padx=5)
tk.Button(toolbar, text="Clear", command=clear_canvas).pack(side=tk.LEFT, padx=5)

# brush size
tk.Button(toolbar, text="S", command=lambda: set_brush(2)).pack(side=tk.LEFT)
tk.Button(toolbar, text="M", command=lambda: set_brush(5)).pack(side=tk.LEFT)
tk.Button(toolbar, text="L", command=lambda: set_brush(10)).pack(side=tk.LEFT)

def set_brush(size):
    global brush_size
    brush_size = size

root.mainloop()