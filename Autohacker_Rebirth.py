#ADVERTISING: Original Concept by CarrotLord (we miss you)
#Remade by LAIB - ILBE

import os
import sys
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox, scrolledtext
import xml.etree.ElementTree as ET


game_exe = "Doukutsu.exe"

def display2():
    print("------------")
    print("")
    
def exist(filename):
    try:
        fileobj = open(filename, "r")
        fileobj.close()
        return 1
    except IOError:
        return 0
        

def str_to_file(filepath, megastr):
    fileobj = open(filepath, "wb")
    fileobj.write(megastr.encode('utf-8'))
    fileobj.close()

def file_to_str(filepath):
    try:
        fileobj = open(filepath, "rb")
        content = fileobj.read().decode('utf-8').strip()
        fileobj.close()
        return content
    except Exception:
        error("Cannot find file: " + filepath)

def apply_hex_stream(doku_file, offset, hex_str, digitstr):
    doku_file.seek(offset, 0)
    i = 0
    while i < len(hex_str):
        char = hex_str[i].lower()
        if char in digitstr:
            two_chars = hex_str[i:i+2].strip()
            if len(two_chars) == 2 and all(c in digitstr for c in two_chars.lower()):
                doku_file.write(bytes([int(two_chars, 16)]))
                i += 2
            else:
                i += 1
        else:
            i += 1

def autohack(patch_files, game_exe):
    if not os.path.isfile(game_exe):
        raise FileNotFoundError(f"Can't find file: {game_exe}")

    with open(game_exe, "r+b") as doku:
        for path in patch_files:
            full_path = os.path.join("hexdata", path)
            print(f"Applying: {full_path}")

            if path.lower().endswith(".xml"):
                tree = ET.parse(full_path)
                root = tree.getroot()

                for field in root.iter("field"):
                    if field.get("type") != "data" or not field.text:
                        continue

                    offset_value = field.get("offset")
                    if not offset_value:
                        raise ValueError(
                            f"Needs attribute offset on {full_path}"
                        )

                    offset_str = offset_value.lower().replace("0x", "")
                    offset = int(offset_str, 16)

                    if offset > 0x400000:
                        offset -= 0x400000

                    apply_hex_stream(doku,offset,field.text,"0123456789abcdef")

            else:
                with open(full_path,"r",encoding="utf-8",errors="ignore") as f:
                    content = f.read()

                for block in content.split("0x"):
                    block = block.strip()

                    if not block:
                        continue

                    try:
                        offset = int(block[:6], 16)
                        data = block[6:]

                        if offset > 0x400000:
                            offset -= 0x400000

                        apply_hex_stream(doku, offset, data, "0123456789abcdef")
                        
                    except ValueError:
                        continue

def find_hex_files():
    """Search hex files on hexdata"""
    files = []
    
    if not os.path.isdir("hexdata"):
        return files
     
    for filename in os.listdir("hexdata"):
        name, extension = os.path.splitext(filename)
        
        if (extension.lower() in (".txt", ".xml") and name.startswith("hex") and name[3:].isdigit()):
            files.append(filename)
            
    return sorted(files, key=lambda filename: int(os.path.splitext(filename)[0][3:]))

def error(msg):
    print("\nError")
    print(msg)
    print("Exiting program...")
    input("")
    sys.exit()

class AutohackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Autohacker 3")
        self.root.geometry("700x450")
        self.root.minsize(600, 400)
        
        self.hackWindow = None       #The code was a little buggy without
        self.name_exe = None         #setting this on None.
        
        # Load exe's configuration
        if exist("settings.dat"):
            self.game_exe = file_to_str("settings.dat")
        else:
            self.game_exe = "Doukutsu.exe"
            str_to_file("settings.dat", self.game_exe)
        
        # Principal Grid
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Left Panel: Files & Buttons
        left_frame = tk.Frame(root, padx=10, pady=10)
        left_frame.grid(row=0, column=0, sticky="nsew")
        left_frame.rowconfigure(0, weight=1)
        
        # Listbox
        self.listbox = tk.Listbox(left_frame, width=25)
        self.listbox.grid(row=0, column=0, sticky="nsew", pady=(0, 10))
        self.listbox.bind('<<ListboxSelect>>', self.on_file_select)
        
        # Action Buttons
        btn_install = ttk.Button(left_frame, text="Install patch", command=self.install_hack_gui)
        btn_install.grid(row=1, column=0, sticky="ew", pady=2)
        
        btn_help = ttk.Button(left_frame, text="Help", command=self.show_help)
        btn_help.grid(row=2, column=0, sticky="ew", pady=2)
        
        btn_change_name = ttk.Button(left_frame, text="Change Name", command=self.hack_window)
        btn_change_name.grid(row=3, column=0, sticky="ew", pady=2)
        
        # Right Panel: Visualizer (I'm a genious)
        right_frame = tk.Frame(root, padx=10, pady=10)
        right_frame.grid(row=0, column=1, sticky="nsew")
        right_frame.rowconfigure(1, weight=1)
        right_frame.columnconfigure(0, weight=1)
        
        lbl_preview = ttk.Label(right_frame, text="Patch Visualizer")
        lbl_preview.grid(row=0, column=0, sticky="w", pady=(0, 5))
        
        self.preview_text = scrolledtext.ScrolledText(right_frame, wrap=tk.WORD, width=50, height=20)
        self.preview_text.grid(row=1, column=0, sticky="nsew")
        self.preview_text.config(state=tk.DISABLED)
        
        # Load files into listbox
        self.load_files()
        
    def load_files(self):
        """Search hex files and put them onto a list"""
        self.listbox.delete(0, tk.END)
        files = find_hex_files()
        
        for filename in files:
            self.listbox.insert(tk.END, filename)
        
    def on_file_select(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return
        filename = self.listbox.get(selection[0])
        filepath = os.path.join("hexdata", filename)

        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            
            self.preview_text.config(state=tk.NORMAL)
            self.preview_text.delete("1.0", tk.END)
            self.preview_text.insert(tk.END, content)
            self.preview_text.config(state=tk.DISABLED)
            
    def install_hack_gui(self):
        files = find_hex_files()
        if not files:
            messagebox.showerror(
                "Error",
                "There's no files on 'hexdata' folder"
            )
            return
        
        msg = (
            f"There's {len(files)} files.\n"
            f"Wanna apply the patch on '{self.game_exe}'?"
            )
            
        if messagebox.askyesno("Confirm Installation", msg):
            try:
                autohack(files, self.game_exe)
                successful_path = (
                     f"Patch installed correctly.\n" 
                     f"Copy {self.game_exe} to the original game folder."
                )
                messagebox.showinfo("Success!", successful_path)
            except Exception as e:
                messagebox.showerror("Error", str(e))
            
    def show_help(self, event=None):
        help_text = (
            "How Works Autohacker 3?\n\n"
            "1. Place your patches (.txt or .xml) into the 'hexdata' folder.\n"
            "2. Choose a file from the left panel to preview it.\n"
            "3. Click on 'Install Patch' to apply hex bytes to Cave Story's exe."
        )
        messagebox.showinfo("Help - Autohacker", help_text)
        
    def on_Developement(self, event=None):
        text = (
            "This funtion is still\n"
            "under Developement."
        )
        messagebox.showinfo("In Developement", text)
        
    def hack_window(self):
        if self.hackWindow is not None:
            self.hackWindow.lift()
            return
        
        self.hackWindow = tk.Toplevel(self.root)
        self.hackWindow.title("Hack Exe's Name")
        self.hackWindow.geometry("320x200")
        
        ttk.Label(self.hackWindow, text="Write the New Exe's Name:").pack(pady=10)
        
        self.name_exe = ttk.Entry(self.hackWindow, width=30)
        self.name_exe.pack()
        
        btn_change = ttk.Button(self.hackWindow, text="Change Name", command=self.hack_name)
        btn_change.pack(pady=10, padx=65)
        
        btn_exe_change = ttk.Button(self.hackWindow, text="How works this", command=self.how_works_hack_window)
        btn_exe_change.pack(pady=10, padx=70)
        
    def hack_name(self):
        if self.name_exe is None:
            return
            
        raw = self.name_exe.get().strip()
        
        if not raw:
            messagebox.showwarning("Warning", "The name can't be empty")
            return
        
        new_name = raw if raw.lower().endswith(".exe") else raw + ".exe"
        
        try:
            str_to_file("settings.dat", new_name)
        except Exception as e:
            messagebox.showerror("Error", f"Could not save settings: {e}")
            return
            
        self.game_exe = new_name
        
        text = ("The Exe's name was changed successfully")
        messagebox.showinfo("Name changed", text)
        
        if self.hackWindow is not None:
            self.hackWindow.destroy()
            self.hackWindow = None
            self.name_exe = None
            
    def how_works_hack_window(self):
        msg = (
            "How works this?\n\n"
            "This lets you change the target executable name stored in "
            "settings.dat. Example: If you're modding "
            "Jenka's Nightmare (mod) you have to go to this window "
            "and change the name to 'JenkasNightmare' (without '.exe'), "
            "Autohacker 3 do it for you ;-)"
        )
        messagebox.showinfo("How works this?", msg)
        
if __name__ == "__main__":
    root = tk.Tk()
    app = AutohackerApp(root)
    root.mainloop()