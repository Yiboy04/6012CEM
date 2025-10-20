import tkinter as tk
from tkinter import font, messagebox


class RoundedCanvas(tk.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def create_round_rect(self, x1, y1, x2, y2, radius=20, **kwargs):
        # draw rounded rectangle using arcs and rectangles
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


class MainPage:
    def __init__(self, root):
        self.root = root
        root.title("Motosport - Home")
        root.configure(bg="#ffffff")
        root.geometry("980x560")
        root.minsize(760, 420)

        # Larger default fonts
        try:
            base = font.nametofont("TkDefaultFont")
            base.configure(family="Segoe UI", size=12)
            textf = font.nametofont("TkTextFont")
            textf.configure(family="Segoe UI", size=12)
        except Exception:
            pass

        # header
        header = tk.Frame(root, bg="#e9e9e9", height=56)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        lbl_icon = tk.Label(header, text="🚗", bg="#e9e9e9", font=(None, 18))
        lbl_icon.pack(side=tk.LEFT, padx=12)
        lbl_app = tk.Label(header, text="Motorsport", bg="#e9e9e9", font=(None, 14, 'bold'))
        lbl_app.pack(side=tk.LEFT)

        # canvas area
        self.canvas = RoundedCanvas(root, bg="#ffffff", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", self._on_resize)

        self.widgets = {}

    def _on_resize(self, event):
        self.canvas.delete("all")
        w = event.width
        h = event.height

        # big Home title
        title_font = font.Font(size=24, weight='bold')
        self.canvas.create_text(24, 72, text="Home", font=title_font, fill="#d21a1a", anchor=tk.W)

        # rounded panel
        panel_w = min(560, int(w * 0.5))
        panel_h = min(200, int(h * 0.45))
        x1 = (w - panel_w) // 2
        y1 = 120
        x2 = x1 + panel_w
        y2 = y1 + panel_h

        # panel shadow
        self.canvas.create_round_rect(x1 + 6, y1 + 8, x2 + 6, y2 + 8, radius=18, fill="#cfcfcf", outline="#cfcfcf")
        # panel background
        self.canvas.create_round_rect(x1, y1, x2, y2, radius=18, fill="#ededed", outline="#e6e6e6")

        # buttons inside panel - simple white rectangles centered
        btn_w = int(panel_w * 0.75)
        btn_h = 42
        btn_x = x1 + (panel_w - btn_w) // 2
        first_y = y1 + 28

        # Book Session button
        b1_y = first_y
        self.canvas.create_rectangle(btn_x, b1_y, btn_x + btn_w, b1_y + btn_h, fill="#ffffff", outline="#dddddd")
        self.canvas.create_text(btn_x + btn_w // 2, b1_y + btn_h // 2, text="Book Session", font=(None, 12, 'bold'))
        self.canvas.create_rectangle(btn_x, b1_y, btn_x + btn_w, b1_y + btn_h, outline="", fill="", tags=("book_btn",))
        self.canvas.tag_bind("book_btn", "<Button-1>", lambda e: self.book_session())

        # Check Session button
        b2_y = first_y + btn_h + 18
        self.canvas.create_rectangle(btn_x, b2_y, btn_x + btn_w, b2_y + btn_h, fill="#ffffff", outline="#dddddd")
        self.canvas.create_text(btn_x + btn_w // 2, b2_y + btn_h // 2, text="Check Session", font=(None, 12, 'bold'))
        self.canvas.create_rectangle(btn_x, b2_y, btn_x + btn_w, b2_y + btn_h, outline="", fill="", tags=("check_btn",))
        self.canvas.tag_bind("check_btn", "<Button-1>", lambda e: self.check_session())

    def book_session(self):
        # launch the booking_place.py as a separate process so it opens its own window
        import subprocess, sys
        subprocess.Popen([sys.executable, "booking_place.py"]) 

    def check_session(self):
        import subprocess, sys
        subprocess.Popen([sys.executable, "booking_check.py"]) 


def main():
    root = tk.Tk()
    MainPage(root)
    root.mainloop()


if __name__ == '__main__':
    main()
