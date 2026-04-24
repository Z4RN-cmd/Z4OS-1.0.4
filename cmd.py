
try:
    import time
    import random
    import sys
    import os
    import ctypes
    import subprocess

    print("Welcome to Z4OS 1.0.3 Beta.")
    name = input("type your username: ")
    password = input("type your password: ")

    username = name
    userpassword = password

    def is_admin():
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False

    current_dir = os.path.join("C:\\Users", username)
    if not os.path.exists(current_dir):
        current_dir = os.path.expanduser("~")


    def get_cmd():
        return input(rf"Z4OS:{current_dir}> ")
    while True:
        cmd = get_cmd()
        if cmd == "exit":
            SC = input("type your password: ")
            if SC == userpassword:
                sys.exit()
            else:
                print(f"{SC} is not your password")
        elif cmd == "disconnect":
            if is_admin():
                os.system('netsh interface set interface "Wi-Fi" disable')
                print("Internet disconnected.")
            else:
                print("If you want use this command you must run this program as administrator")
        elif cmd == "cls" or cmd == "clear":
            os.system("cls" if os.name == "nt" else "clear")
        elif cmd == "time":
            print(time.ctime())
        elif cmd.startswith("open "):
            target = cmd[5:].strip()
            
            if not os.path.isabs(target):
                path = os.path.join(current_dir, target)
            else:
                path = target
            
            if os.path.isfile(path):
                
                if path.lower().endswith(".exe"):
                    try:
                        subprocess.run([path])
                    except Exception as e:
                        print(f"cannot run file: {e}")
                else:
                    try:
                        with open(path, "r", encoding="utf8") as f:
                            print("\n--- FILE CONTENT ---")
                            print(f.read())
                            print("---END FILE---\n")
                    except Exception as e:
                        print(f"File exists but cannot be opened as text: {e}")
            else:
                print("file not found.")
    
        elif cmd.startswith("cd "):
            target = cmd[3:]
            if not os.path.isabs(target):
                target = os.path.join(current_dir, target)
            try:
                os.chdir(target)
                current_dir = os.getcwd()
            except FileNotFoundError:
                print("Directory not found")
        elif cmd == "status":
            if is_admin():
                print("Administrator")
            else:
                print("user")
        elif cmd == "help":
            print("""
                Available commands:
                - help        : show this help
                - exit        : exit pyOS
                - cls         : clear screen
                - time        : show system time
                - status      : show user status
                - open <file> : open file
                - cd <dir>    : change directory
                - disconnect  : disable internet (admin only)
                - whoami      : view the user data
    
                """)
        
        elif cmd == "whoami":
            print(f"username: {username}")
            print(f"password:******")
        elif cmd == "sudo$ whoami /all":
            print(f"username:{username}")
            print(f"password:{password}")
            print(f"email: NOT AVALAIBLE NOW")                
        
        elif cmd == "dir" or cmd == "ls":
            os.system("dir" if os.name == "nt" else "ls")
        else:
            print(f"{cmd} is not a is not recognized as commands.")
except Exception as e:
    print(e)
    input("type enter to continue: ")   
            