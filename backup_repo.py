import os
import shutil
import tkinter as tk
from tkinter import messagebox

SRC_DIR = r"C:\Users\nhathyy\AppData\LocalLow\semiwork\Repo\saves"
DST_DIR = r"D:\backupREPO" 

def copy_folder(src, dst):
    if not os.path.exists(src):
        raise FileNotFoundError(f"Đéo tìm thấy: {src}")

    if os.path.exists(dst):
        shutil.rmtree(dst)


    shutil.copytree(src, dst)

def backup_to_d():
    try:
        copy_folder(SRC_DIR, DST_DIR)
        messagebox.showinfo("Done")
    except Exception as e:
        messagebox.showerror("Backup đéo được:\n{e}")

def restore_to_c():
    try:
        copy_folder(DST_DIR, SRC_DIR)
        messagebox.showinfo("Done")
    except Exception as e:
        messagebox.showerror("Backup đéo được:\n{e}")

def main():
    root = tk.Tk()
    root.title("Backup Repo")
    root.geometry("360x160")
    root.resizable(False, False)

    lbl = tk.Label(root, text="backupREPO", font=("Segoe UI", 11))
    lbl.pack(pady=10)

    btn_backup = tk.Button(
        root,
        text="⬆ Backup C: ➜ D:",
        font=("Segoe UI", 10),
        width=25,
        command=backup_to_d,
        bg="#e6f7ff"
    )
    btn_backup.pack(pady=5)

    btn_restore = tk.Button(
        root,
        text="⬇ Restore D: ➜ C:",
        font=("Segoe UI", 10),
        width=25,
        command=restore_to_c,
        bg="#fff7e6"
    )
    btn_restore.pack(pady=5)

    note = tk.Label(
        root,
        text="LOL.",
        font=("Segoe UI", 8),
        fg="gray"
    )
    note.pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
