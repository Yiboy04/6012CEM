import tkinter as tk
from tkinter import messagebox, font
import os
import hashlib
from users import load_users
from signup import SignUpWindow
import mainpage


def run_login():
    class RoundedCanvas(tk.Canvas):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

        def create_round_rect(self, x1, y1, x2, y2, radius=25, **kwargs):
            if radius > (x2 - x1) / 2:
                radius = (x2 - x1) / 2
            if radius > (y2 - y1) / 2:
                radius = (y2 - y1) / 2
            self.create_arc(x1, y1, x1 + 2 * radius, y1 + 2 * radius, start=90, extent=90, style=tk.PIESLICE, **kwargs)
            self.create_arc(x2 - 2 * radius, y1, x2, y1 + 2 * radius, start=0, extent=90, style=tk.PIESLICE, **kwargs)
            self.create_arc(x2 - 2 * radius, y2 - 2 * radius, x2, y2, start=270, extent=90, style=tk.PIESLICE, **kwargs)
            self.create_arc(x1, y2 - 2 * radius, x1 + 2 * radius, y2, start=180, extent=90, style=tk.PIESLICE, **kwargs)
            self.create_rectangle(x1 + radius, y1, x2 - radius, y2, **kwargs)
            self.create_rectangle(x1, y1 + radius, x2, y2 - radius, **kwargs)


    class LoginApp:
        def __init__(self, root):
            self.root = root
            root.title("Motosport - Login")
            root.configure(bg="#f2f2f2")
            root.geometry("980x560")
            root.minsize(820, 460)

            # Increase default fonts for clarity
            try:
                base = font.nametofont("TkDefaultFont")
                base.configure(family="Segoe UI", size=12)
                textf = font.nametofont("TkTextFont")
                textf.configure(family="Segoe UI", size=12)
            except Exception:
                pass

            header = tk.Frame(root, bg="#e9e9e9", height=60)
            header.pack(fill=tk.X, side=tk.TOP)
            header.pack_propagate(False)

            lbl_icon = tk.Label(header, text="🚗", bg="#e9e9e9", font=(None, 20))
            lbl_icon.pack(side=tk.LEFT, padx=12)
            lbl_app = tk.Label(header, text="Motosport", bg="#e9e9e9", font=(None, 16, 'bold'))
            lbl_app.pack(side=tk.LEFT)

            self.canvas = RoundedCanvas(root, bg="#f2f2f2", highlightthickness=0)
            self.canvas.pack(fill=tk.BOTH, expand=True)
            self.canvas.bind("<Configure>", self._on_resize)

            # store widgets
            self.widgets = {}

            # users will be loaded from note.txt (username:sha256)
            self._users = {}
            self._notes_path = os.path.join(os.path.dirname(__file__), "note.txt")
            self._users = load_users(self._notes_path)

        def _on_resize(self, event):
            self.canvas.delete("all")
            w = event.width
            h = event.height
            self.canvas.create_rectangle(0, 0, w, h, fill="#f2f2f2", outline="#f2f2f2")

            panel_w = min(760, int(w * 0.85))
            panel_h = min(300, int(h * 0.6))
            x1 = (w - panel_w) // 2
            y1 = (h - panel_h) // 2 + 10
            x2 = x1 + panel_w
            y2 = y1 + panel_h

            self.canvas.create_round_rect(x1, y1, x2, y2, radius=12, fill="#d6d6d6", outline="#d6d6d6")

            title_font = font.Font(size=24, weight="bold")
            self.canvas.create_text(w // 2, y1 - 36, text="L o g i n", font=title_font)

            label_font = font.Font(size=13)
            entry_w = int(panel_w * 0.58)
            label_x = x1 + 24
            entry_x = label_x + 160
            row_y_start = y1 + 36
            row_spacing = 64

            self.canvas.create_text(label_x + 70, row_y_start, text="Username :", font=label_font, anchor=tk.W)
            if "username" not in self.widgets:
                self.widgets["username"] = tk.Entry(self.root, bd=0, bg="#ffffff", relief=tk.FLAT, font=(None, 11))
            self._place_widget(self.widgets["username"], entry_x, row_y_start - 10, entry_w, 26)

            self.canvas.create_text(label_x + 70, row_y_start + row_spacing, text="Password :", font=label_font, anchor=tk.W)
            if "password" not in self.widgets:
                self.widgets["password"] = tk.Entry(self.root, show="*", bd=0, bg="#ffffff", relief=tk.FLAT, font=(None, 11))
            self._place_widget(self.widgets["password"], entry_x, row_y_start + row_spacing - 10, entry_w, 26)

            btn_w = 90
            btn_h = 32
            btn_x = w // 2 - btn_w // 2
            btn_y = y1 + panel_h - 70

            self.canvas.create_round_rect(btn_x + 2, btn_y + 4, btn_x + btn_w + 2, btn_y + btn_h + 4, radius=8, fill="#a34f4f", outline="#a34f4f")
            self.canvas.create_round_rect(btn_x, btn_y, btn_x + btn_w, btn_y + btn_h, radius=8, fill="#d96b6b", outline="#d96b6b")
            self.canvas.create_text(btn_x + btn_w // 2, btn_y + btn_h // 2, text="Login", font=(None, 10, 'bold'))
            btn_id = self.canvas.create_rectangle(btn_x, btn_y, btn_x + btn_w, btn_y + btn_h, outline="", fill="", tags=("login_btn",))
            self.canvas.tag_bind("login_btn", "<Button-1>", lambda e: self.try_login())

            small_w = 120
            small_h = 30
            left_x = x1 + 12
            right_x = x2 - small_w - 12
            small_y = y2 - 40

            self.canvas.create_round_rect(left_x, small_y, left_x + small_w, small_y + small_h, radius=8, fill="#ffffff", outline="#bfbfbf")
            self.canvas.create_text(left_x + small_w // 2, small_y + small_h // 2, text="Forget Password?", font=(None, 9), fill="#2b73d6")
            self.canvas.create_rectangle(left_x, small_y, left_x + small_w, small_y + small_h, outline="", fill="", tags=("forget_btn",))
            self.canvas.tag_bind("forget_btn", "<Button-1>", lambda e: self.forgot_password())

            self.canvas.create_round_rect(right_x, small_y, right_x + small_w, small_y + small_h, radius=8, fill="#ffffff", outline="#bfbfbf")
            self.canvas.create_text(right_x + small_w // 2, small_y + small_h // 2, text="Create Account", font=(None, 9), fill="#2b73d6")
            self.canvas.create_rectangle(right_x, small_y, right_x + small_w, small_y + small_h, outline="", fill="", tags=("create_btn",))
            self.canvas.tag_bind("create_btn", "<Button-1>", lambda e: self.create_account())

        def _place_widget(self, widget, x, y, w, h):
            widget.place(x=x, y=y + 60, width=w, height=h)

        def try_login(self):
            username = self.widgets["username"].get().strip()
            password = self.widgets["password"].get()
            if not username or not password:
                messagebox.showwarning("Missing", "Please enter both username and password.")
                return
            expected_hash = self._users.get(username)
            pw_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
            if expected_hash and expected_hash == pw_hash:
                # successful login: close login window and open main page
                try:
                    self.root.destroy()
                except Exception:
                    pass
                # open main page (creates its own Tk root)
                mainpage.main()
            else:
                messagebox.showerror("Login Failed", "Incorrect username or password.")

        def forgot_password(self):
            messagebox.showinfo("Forgot Password", "Password recovery is not implemented in this demo.")

        def create_account(self):
            def on_created(new_user):
                self._users = load_users(self._notes_path)

            if hasattr(self, "signup_win") and getattr(self, "signup_win"):
                try:
                    if self.signup_win.winfo_exists():
                        self.signup_win.lift()
                        return
                except Exception:
                    pass

            self.signup_win = SignUpWindow(self.root, self._notes_path, on_created)

    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()


if __name__ == '__main__':
    run_login()
