import tkinter as tk
from tkinter import messagebox, font
import hashlib
import users
import os


class SignUpWindow(tk.Toplevel):
    def __init__(self, parent, notes_path, on_created=None):
        super().__init__(parent)
        self.parent = parent
        self.notes_path = notes_path
        self.on_created = on_created
        self.title("Create Account")
        self.geometry("460x300")
        self.resizable(False, False)

        # Larger fonts
        try:
            base = font.nametofont("TkDefaultFont")
            base.configure(family="Segoe UI", size=12)
            textf = font.nametofont("TkTextFont")
            textf.configure(family="Segoe UI", size=12)
        except Exception:
            pass

        lbl = tk.Label(self, text="Create a new account", font=(None, 16, 'bold'))
        lbl.pack(pady=(14, 8))

        frm = tk.Frame(self)
        frm.pack(padx=12, pady=6, fill=tk.X)

        tk.Label(frm, text="Username:").grid(row=0, column=0, sticky=tk.W, pady=6)
        self.entry_user = tk.Entry(frm)
        self.entry_user.grid(row=0, column=1, sticky=tk.EW, padx=8)

        tk.Label(frm, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=6)
        self.entry_pw = tk.Entry(frm, show="*")
        self.entry_pw.grid(row=1, column=1, sticky=tk.EW, padx=8)

        tk.Label(frm, text="Confirm:").grid(row=2, column=0, sticky=tk.W, pady=6)
        self.entry_pw2 = tk.Entry(frm, show="*")
        self.entry_pw2.grid(row=2, column=1, sticky=tk.EW, padx=8)

        frm.columnconfigure(1, weight=1)

        btn = tk.Button(self, text="Create", command=self.do_create, bg="#d96b6b", fg="#ffffff", font=(None, 11, 'bold'))
        btn.pack(pady=12)

    def do_create(self):
        u = self.entry_user.get().strip()
        p1 = self.entry_pw.get()
        p2 = self.entry_pw2.get()
        if not u or not p1:
            messagebox.showwarning("Missing", "Please provide username and password.", parent=self)
            return
        if len(u) < 1 or len(p1) < 1:
            messagebox.showwarning("Too short", "Username must be >=1 chars and password >=1 chars.", parent=self)
            return
        if p1 != p2:
            messagebox.showwarning("Mismatch", "Passwords do not match.", parent=self)
            return

        # load existing users to check uniqueness
        existing = users.load_users(self.notes_path)
        if u in existing:
            messagebox.showerror("Exists", "That username already exists.", parent=self)
            return

        pw_hash = hashlib.sha256(p1.encode('utf-8')).hexdigest()
        try:
            users.save_user(self.notes_path, u, pw_hash)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save user: {e}", parent=self)
            return

        messagebox.showinfo("Created", "Account created successfully.", parent=self)
        if callable(self.on_created):
            self.on_created(u)
        self.destroy()
