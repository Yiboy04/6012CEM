import tkinter as tk
from tkinter import font, messagebox
import subprocess
import sys
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--place", default="")
    args = parser.parse_args()
    place = args.place

    root = tk.Tk()
    root.title("Booking Session - Select time")
    root.geometry("900x560")

    # Larger fonts for clarity
    try:
        base = font.nametofont("TkDefaultFont")
        base.configure(family="Segoe UI", size=12)
        textf = font.nametofont("TkTextFont")
        textf.configure(family="Segoe UI", size=12)
    except Exception:
        pass

    header = tk.Frame(root, bg="#e9e9e9", height=56)
    header.pack(fill=tk.X)
    tk.Label(header, text="🚗", bg="#e9e9e9", font=(None, 18)).pack(side=tk.LEFT, padx=10)
    tk.Label(header, text="Motorsport", bg="#e9e9e9", font=(None, 14, 'bold')).pack(side=tk.LEFT)

    title_font = font.Font(size=22, weight='bold')
    tk.Label(root, text="Booking Session", font=title_font, fg="#d21a1a").pack(anchor=tk.W, padx=20, pady=(12, 6))

    panel = tk.Frame(root, bg="#ededed")
    panel.place(relx=0.5, rely=0.35, anchor=tk.N, width=700, height=320)

    tk.Label(panel, text="Select a time", bg="#ededed", font=(None, 13, 'bold')).pack(pady=(12, 6))

    var = tk.StringVar(value="10.00am - 12.00pm")

    options = [
        "10.00am - 12.00pm",
        "1.00pm - 5.00pm",
        "6.00pm - 8.00pm",
    ]

    for opt in options:
        frm = tk.Frame(panel, bg="#ededed")
        frm.pack(fill=tk.X, padx=28, pady=6)
        rb = tk.Radiobutton(frm, text=opt, variable=var, value=opt, bg="#ffffff", indicatoron=False, width=44, padx=10)
        rb.pack(side=tk.LEFT, fill=tk.X, expand=True)

    def go_next():
        sel = var.get()
        if not sel:
            messagebox.showwarning("Choose one", "Please select a time.")
            return
        cmd = [sys.executable, "booking_details.py", "--place", place, "--time", sel]
        subprocess.Popen(cmd)
        root.destroy()

    # Move the Next button inside the panel so it's below the selection
    btn = tk.Button(panel, text="Next", command=go_next, bg="#d96b6b", fg="#fff", font=(None, 11, 'bold'))
    btn.pack(pady=(8, 12))

    root.mainloop()


if __name__ == '__main__':
    main()
