
import json
import os
import tkinter as tk
from tkinter import messagebox, scrolledtext
import subprocess

# Path to the JSON file
json_file = 'shortcuts.json'


# Function to update the JSON file
def update_json_file(key, value):
    if not os.path.exists(json_file):
        with open(json_file, 'w') as f:
            json.dump({}, f)

    with open(json_file, 'r') as f:
        data = json.load(f)

    data[key] = value
    
    with open(json_file, 'w') as f:
        json.dump(data, f, indent=4)

# Function to view the JSON file
def view_json():
    if not os.path.exists(json_file):
        print("File not there")
        messagebox.showinfo("Info", "JSON file does not exist.")
        return
    
    with open(json_file, 'r') as f:
        data = json.load(f)
        
    view_window = tk.Toplevel(root)
    view_window.title("View JSON")
    view_window.geometry("500x400")


    text_area = scrolledtext.ScrolledText(view_window, wrap=tk.WORD, font=("Courier", 12))
    text_area.pack(expand=True, fill='both', padx=10, pady=10)

    formatted_json = json.dumps(data, indent=4)
    text_area.insert(tk.END, formatted_json)
    text_area.config(state='disabled')


def delete_entry_by_line(line_number):
    if not os.path.exists(json_file):
        messagebox.showinfo("Info", "JSON file does not exist.")
        return

    with open(json_file, 'r') as f:
        lines = f.readlines()

    try:
        line_number = int(line_number)
        if line_number < 1 or line_number+1 > len(lines)-1:
            raise ValueError("Line number out of range or check the hot key")

        del lines[line_number]

        with open(json_file, 'w') as f:
            f.writelines(lines)

        messagebox.showinfo("Success", f"Deleted line {line_number} from JSON file.")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI function
def show_gui():
    def submit():
        key = key_entry.get()
        value = value_entry.get()
        if key and value:
            update_json_file(key, value)
            messagebox.showinfo("Success", f"Added {key}: {value} to JSON file.")
            key_entry.delete(0, tk.END)
            value_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter both key and value.")

    global root
    root = tk.Tk()
    root.title("Update hotkeys")
    root.geometry("350x165")

    tk.Label(root, text="Hot key:").grid(row=0, column=0, padx=10, pady=5)
    key_entry = tk.Entry(root)
    key_entry.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(root, text="Value:").grid(row=1, column=0, padx=10, pady=5)
    value_entry = tk.Entry(root)
    value_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(root, text="Line to Delete:").grid(row=2, column=0, padx=10, pady=5)
    line_entry = tk.Entry(root)
    line_entry.grid(row=2, column=1, padx=10, pady=5)

    submit_button = tk.Button(root, text="Submit", command=submit)
    submit_button.grid(row=3, column=0, padx=10, pady=10)

    view_button = tk.Button(root, text="Hot keys", command=view_json)
    view_button.grid(row=3, column=1, padx=10, pady=10)

    def delete():
        line = line_entry.get()
        if line:
            delete_entry_by_line(line)
            line_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a line number.")

    delete_button = tk.Button(root, text="Delete Line", command=delete)
    delete_button.grid(row=3, column=2, padx=10, pady=10)

    root.mainloop()

# Launch the GUI
show_gui()
