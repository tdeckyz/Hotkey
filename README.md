# Hotkey and GUI for updating shortcuts
A python-based automation tool that allows one to assign hotkeys to type predefined message.
This is a simple project made just to make life easier by not having to type the same thing over and over again. Best when converted and run as an executable file

---

## Features
- Global Hotkey listener that types messages instantly
- Simple GUI to all, view and delete hotkeys (To avoid syntax error in the JSON file)
- Prevents multiple instances of the script (kills the exe program running)
- Al activities logged to a file ('hotkey_log.txt')
- Fully editable JSON file

---
## Project Structure
- hotkey.py         #main program running the hotkey
- update.py         #GUI to add, view and delete hotkeys
- shortcuts.json    #stores hotkey and message pairs. Created using update.py/update.exe if missing
- requirments.txt   #python dependencies
- README.md         #This file

---
## Installation
***Clone the repository***

git clone https://github.com/tdeckyz/Hotkey.git
pip install -r requirements.txt

pyinstaller --onefile hotkey.py
pyinstaller --onefile update.py 
