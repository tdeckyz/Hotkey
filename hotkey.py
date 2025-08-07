import json
import keyboard
import sys
import logging
import time
import os
import psutil
import threading

shortcuts = {}

# Configure logging
logging.basicConfig(
    filename="hotkey_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


# Track last trigger time for each message
last_triggered = {}
THROTTLE_SECONDS = 1 # Minimum time between hotkey triggers

def terminate_existing_instances(exe_name):
    current_pid = os.getpid()
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            if proc.info['name'] == exe_name and proc.info['pid'] != current_pid:
                logging.info(f"Terminating existing instance with PID {proc.info['pid']}")
                proc.terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

#Clearing up all the hotkeys that has been applied
def clear_hotkeys():
    keyboard.clear_all_hotkeys()
    
# Load shortcuts from file with error handling
def load_shortcuts(json_path):
    try:
        with open(json_path, "r") as f:
            loaded_shortcuts = json.load(f)
            return loaded_shortcuts
    except FileNotFoundError:
        logging.error(f"Unable to find {json_path}. Current directory: {os.getcwd()}")
        sys.exit(1)

# Checking for existing hotkeys
def check_hotkeys():
    if keyboard._hotkeys:
        logging.info(f"{len(keyboard._hotkeys)} hotkey(s) currently registered. Clearing hotkeys")
        clear_hotkeys()
    else:
        logging.info("No hotkeys are currently registered.")

#creating hotkey action
def create_hotkey_action(message):
    def action():
        def run():
            now = time.time()
            if message not in last_triggered or now - last_triggered[message] > THROTTLE_SECONDS:
                last_triggered[message] = now
                logging.info(f"Hotkey triggered: typing message -> {message}")
                keyboard.write(message, delay=0.02)
                keyboard.release('ctrl')
                keyboard.release('alt')
                keyboard.release('shift')
                print("Finished typing")
            else:
                logging.info(f"Hotkey for '{message}' throttled.")
        threading.Thread(target=run).start()
    return action

# Register each hotkey
def register_hotkeys(shortcuts):
    for hotkey, message in shortcuts.items():
        keyboard.add_hotkey(hotkey, create_hotkey_action(message), suppress=True)
    logging.info(f"Registered {len(shortcuts)} hotkey(s). Press 'Esc' to exit.")

if __name__ == "__main__":
    terminate_existing_instances("hotkey.exe")
    check_hotkeys()
    shortcuts = load_shortcuts("shortcuts.json")
    register_hotkeys(shortcuts)
        
    keyboard.add_hotkey('ctrl+alt+q', lambda: sys.exit(0))

    # Keep the app running
    try:
        while True:
            time.sleep(.03) # Keeps the program alive without blocking other operations
    except KeyboardInterrupt:
        logging.info("Program interrupted and exiting.")
