import os
import sys
import subprocess

# Отключаем консоль
if sys.platform == "win32":
    import ctypes
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

# Запускаем launcher.py
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.Popen([sys.executable, "launcher.py"], creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0)