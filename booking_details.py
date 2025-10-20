import tkinter as tk
from tkinter import messagebox, font
import argparse
import os


def save_booking(path, data: dict):
    dirp = os.path.dirname(path)
    if dirp and not os.path.exists(dirp):
        os.makedirs(dirp, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(str(data) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--place", default="")
    parser.add_argument("--time", default="")
    args = parser.parse_args()

    root = tk.Tk()
    root.title("Booking Session - Details")
    root.geometry("980x620")

    # Apply larger, clearer default fonts (Windows-friendly)
    try:
        base = font.nametofont("TkDefaultFont")
        base.configure(family="Segoe UI", size=12)
        textf = font.nametofont("TkTextFont")
        textf.configure(family="Segoe UI", size=12)
        fixed = font.nametofont("TkFixedFont")
        fixed.configure(family="Consolas", size=11)
    except Exception:
        pass

    header = tk.Frame(root, bg="#e9e9e9", height=56)
    header.pack(fill=tk.X)
    tk.Label(header, text="🚗", bg="#e9e9e9", font=(None, 18)).pack(side=tk.LEFT, padx=10)
    tk.Label(header, text="Motorsport", bg="#e9e9e9", font=(None, 14, 'bold')).pack(side=tk.LEFT)

    tk.Label(root, text="Booking Session", fg="#d21a1a", font=(None, 22, 'bold')).pack(anchor=tk.W, padx=20, pady=(12, 6))

    panel = tk.Frame(root, bg="#ededed")
    panel.place(relx=0.5, rely=0.25, anchor=tk.N, width=820, height=400)

    tk.Label(panel, text="Enter the details", bg="#ededed", font=(None, 13, 'bold')).pack(pady=(10, 6))

    # Place-specific phone numbers
    PLACE_PHONES = {
        "Motorsport Batu Kawan": "04-123 4567",
        "Motorsport Georgetown": "04-555 7890",
        "Motorsport Kulim": "04-987 6543",
    }
    phone_number = PLACE_PHONES.get(args.place, "N/A")

    phone_bar = tk.Frame(panel, bg="#e3f2fd")
    phone_bar.pack(fill=tk.X, padx=12, pady=(0, 8))
    tk.Label(phone_bar, text=f"Workshop phone: {phone_number}", bg="#e3f2fd", fg="#0b5394", font=(None, 12, 'bold')).pack(anchor=tk.W, padx=8, pady=6)

    frm = tk.Frame(panel, bg="#ededed")
    frm.pack(padx=18, pady=6, fill=tk.BOTH, expand=True)

    left = tk.Frame(frm, bg="#ededed")
    right = tk.Frame(frm, bg="#ededed")
    left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(6, 20))
    right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    tk.Label(left, text="Driver's name", bg="#ededed").pack(anchor=tk.W)
    entry_name = tk.Entry(left)
    entry_name.pack(fill=tk.X, pady=(2, 8))

    tk.Label(left, text="Service type", bg="#ededed").pack(anchor=tk.W)
    service_var = tk.StringVar(value="Standard Service")
    service_options = ["Standard Service", "Full Service", "Engine Check", "Tire Service"]
    service_menu = tk.OptionMenu(left, service_var, *service_options)
    service_menu.config(width=30)
    service_menu.pack(fill=tk.X, pady=(2, 8))

    # price mapping for services
    service_prices = {
        "Standard Service": 400,
        "Full Service": 700,
        "Engine Check": 250,
        "Tire Service": 180,
    }

    tk.Label(left, text="Payment type", bg="#ededed").pack(anchor=tk.W)
    payment_var = tk.StringVar(value="Cash")
    payment_options = ["Cash", "Card", "Online Banking"]
    payment_menu = tk.OptionMenu(left, payment_var, *payment_options)
    payment_menu.config(width=30)
    payment_menu.pack(fill=tk.X, pady=(2, 8))

    # show a small price note that updates based on selected service
    price_label = tk.Label(left, text="(Price: RM400)", bg="#ededed", fg="#333")
    price_label.pack(anchor=tk.W)

    def update_price(*args):
        svc = service_var.get()
        price = service_prices.get(svc, 0)
        price_label.config(text=f"(Price: RM{price})")

    # bind update when service selection changes
    try:
        service_var.trace_add('write', update_price)
    except AttributeError:
        service_var.trace('w', lambda *a: update_price())

    tk.Label(right, text="* Car's plate number", bg="#ededed").pack(anchor=tk.W)
    entry_plate = tk.Entry(right)
    entry_plate.pack(fill=tk.X, pady=(2, 8))

    tk.Label(right, text="* Car model", bg="#ededed").pack(anchor=tk.W)
    entry_model = tk.Entry(right)
    entry_model.pack(fill=tk.X, pady=(2, 8))

    def proceed():
        name = entry_name.get().strip()
        plate = entry_plate.get().strip()
        model = entry_model.get().strip()
        service = service_var.get().strip()
        payment = payment_var.get().strip()
        if not plate or not model:
            messagebox.showwarning("Missing", "Please complete required fields (*).")
            return
        booking = {
            "place": args.place,
            "time": args.time,
            "name": name,
            "plate": plate,
            "model": model,
            "service": service,
            "payment": payment,
            "phone": phone_number,
        }
        save_booking(os.path.join(os.path.dirname(__file__), "bookings.txt"), booking)
        messagebox.showinfo("Saved", "Booking saved.")
        root.destroy()

    btn = tk.Button(panel, text="Proceed", command=proceed)
    btn.pack(pady=6)

    root.mainloop()


if __name__ == '__main__':
    main()
