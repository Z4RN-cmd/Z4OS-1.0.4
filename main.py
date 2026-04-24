try:
    
    import platform
    import sys
    import tkinter as tk
    import subprocess
    import os
    CLI_FILE = {"cmd.py", "clock.py", "filemanager.py", "notepad.py"}
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    APP_FOLDER = os.path.join(BASE_DIR)
    fullscreen = False
    def app_open(file_name):
        full_path = os.path.join(APP_FOLDER, file_name)

        if not os.path.exists(full_path):
            print("File tidak ditemukan:", full_path)
            return

        system = platform.system()

        if system == "Windows":
            if file_name.lower() in CLI_FILE:
                subprocess.Popen(
                    [sys.executable, full_path],
                    creationflags=subprocess.CREATE_NEW_CONSOLE
                )
            else:
                subprocess.Popen([
                    sys.executable,
                    full_path
                ])
            
            
          
        elif system == "Linux":
            try:
                subprocess.Popen([
                "gnome-terminal",
                "--",
                "python3",
                full_path
                ])
            except FileNotFoundError:
                subprocess.Popen([
                    "python3",
                    full_path
                    
                ])

        else:
            print("OS not supported. If you want this OS supported please contact Z4RN01@outlook.com", system)
    def toggle_fullscreen():
        global fullscreen
        fullscreen = not fullscreen
        root.attributes("-fullscreen", fullscreen)
    def handle_key(event):
        if event.keysym == "F11":
            toggle_fullscreen()
        elif event.keysym == "Escape" and fullscreen:
            root.attributes("-fullscreen", False)




    root = tk.Tk()
    root.title("Z4OS DEMO")
    root.configure(bg="#008080")
    root.geometry("600x500")

    root.bind("<Key>", handle_key)
    root.focus_set()
    btn1 = tk.Button(
        root,
        text="Cmd",
        width=10,
        height=3,
        bg="#C0C0C0",
        command=lambda: app_open("cmd.py")
    )
    btn1.place(x=50, y=50)

    btn2 = tk.Button(
        root,
        text="Notepad",
        width=10,
        height=3,
        bg="#C0C0C0",
        command=lambda: app_open("notepad.py")
    )
    btn2.place(x=50, y=150)
    btn3 = tk.Button(
        root,
        text="Clock",
        width=10,
        height=3,
        bg="#C0C0C0",
        command=lambda: app_open("clock.py")
    )
    btn3.place(x=50, y=250)
    btn4 = tk.Button(
        root,
        text="Calculator",
        width=10,
        height=3,
        bg="#C0C0C0",
        command=lambda: app_open("Calculator.py")
    )
    btn4.place(x=200, y=50)
    btn5 = tk.Button(
        root,
        text="Paint",
        width=10,
        height=3,
        bg="#C0C0C0",
        command=lambda: app_open("paint.py")
    )
    btn5.place(x=200, y=150)
    btn6 = tk.Button(
        root,
        text="File Manager",
        width=10,
        height=3,
        bg="#C0C0C0",
        command=lambda: app_open("filemanager.py")
    )
    btn6.place(x=200, y=250)
    btn7 = tk.Button(
        root,
        text="Capp",
        width=10,
        height=3,
        bg="#C0C0C0",
        command=lambda: app_open("Capp.py")
    )
    btn7.place(x=50, y=350)
    root.mainloop()
except Exception as e:
    print(e)
    input("Type enter to continue")