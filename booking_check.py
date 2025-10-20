import tkinter as tk
from tkinter import font, ttk, messagebox
import os
import ast


def load_bookings(path):
    bookings = []
    if not os.path.exists(path):
        return bookings
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = ast.literal_eval(line)
                    if isinstance(data, dict):
                        bookings.append(data)
                except Exception:
                    # ignore malformed lines
                    continue
    except Exception:
        pass
    return bookings


def write_bookings(path, bookings):
    try:
        with open(path, 'w', encoding='utf-8') as f:
            for b in bookings:
                f.write(repr(b) + '\n')
    except Exception:
        pass


def make_card(parent, booking, idx, on_edit, on_delete):
    card = tk.Frame(parent, bg="#ffffff", bd=0, relief=tk.FLAT)
    inner = tk.Frame(card, bg="#ffffff")
    inner.pack(padx=6, pady=6, fill=tk.BOTH, expand=True)

    # top row: Plate and Name with controls on the right
    top = tk.Frame(inner, bg="#ffffff")
    top.pack(fill=tk.X)
    left_top = tk.Frame(top, bg="#ffffff")
    left_top.pack(side=tk.LEFT, fill=tk.X, expand=True)
    tk.Label(left_top, text="Car's Plate", bg="#ffffff", fg="#777", font=(None, 11, 'bold')).pack(side=tk.LEFT, padx=(6,40))
    tk.Label(left_top, text="Driver's Name", bg="#ffffff", fg="#777", font=(None, 11, 'bold')).pack(side=tk.LEFT, padx=(40,0))

    controls = tk.Frame(top, bg="#ffffff")
    controls.pack(side=tk.RIGHT)
    btn_edit = tk.Button(controls, text="Edit", width=8, command=lambda: on_edit(idx))
    btn_edit.pack(side=tk.TOP, padx=6, pady=2)
    btn_del = tk.Button(controls, text="Delete", width=8, command=lambda: on_delete(idx))
    btn_del.pack(side=tk.TOP, padx=6, pady=2)

    vals = tk.Frame(inner, bg="#ffffff")
    vals.pack(fill=tk.X, pady=(4,8))
    tk.Label(vals, text=booking.get("plate", "-"), bg="#ffffff", font=(None, 12)).pack(side=tk.LEFT, padx=(6,80))
    tk.Label(vals, text=booking.get("name", "-"), bg="#ffffff", font=(None, 12)).pack(side=tk.LEFT, padx=(80,0))

    # bottom row: Time and Location
    bot = tk.Frame(inner, bg="#ffffff")
    bot.pack(fill=tk.X)
    tk.Label(bot, text="Time", bg="#ffffff", fg="#777", font=(None, 11, 'bold')).pack(side=tk.LEFT, padx=(6,120))
    tk.Label(bot, text="Location", bg="#ffffff", fg="#777", font=(None, 11, 'bold')).pack(side=tk.LEFT, padx=(40,0))

    botvals = tk.Frame(inner, bg="#ffffff")
    botvals.pack(fill=tk.X, pady=(4,6))
    tk.Label(botvals, text=booking.get("time", "-"), bg="#ffffff", font=(None, 12)).pack(side=tk.LEFT, padx=(6,120))
    tk.Label(botvals, text=booking.get("place", "-"), bg="#ffffff", font=(None, 12)).pack(side=tk.LEFT, padx=(80,0))

    # phone row
    phone_frame = tk.Frame(inner, bg="#ffffff")
    phone_frame.pack(fill=tk.X, pady=(2, 0))
    tk.Label(phone_frame, text="Contact", bg="#ffffff", fg="#777", font=(None, 11, 'bold')).pack(side=tk.LEFT, padx=(6, 40))
    tk.Label(phone_frame, text=booking.get("phone", "-"), bg="#ffffff", font=(None, 12)).pack(side=tk.LEFT, padx=(6, 0))

    return card


def main():
    path = os.path.join(os.path.dirname(__file__), "bookings.txt")
    bookings = load_bookings(path)

    root = tk.Tk()
    root.title("Check Session")
    root.geometry("820x480")

    # Larger default fonts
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

    tk.Label(root, text="Check Session", fg="#d21a1a", font=(None, 22, 'bold')).pack(anchor=tk.W, padx=20, pady=(12, 6))

    panel = tk.Frame(root, bg="#ededed")
    panel.place(relx=0.5, rely=0.35, anchor=tk.N, width=740, height=340)

    # inside panel, create a canvas+scrollbar to list cards
    canvas = tk.Canvas(panel, bg="#ededed", highlightthickness=0)
    scrollbar = ttk.Scrollbar(panel, orient=tk.VERTICAL, command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg="#ededed")

    scroll_frame_id = canvas.create_window((0,0), window=scroll_frame, anchor='nw')

    def on_frame_config(e):
        # update scrollregion when inner frame changes
        canvas.configure(scrollregion=canvas.bbox('all'))

    def on_canvas_config(e):
        # make the inner frame width match the canvas width
        canvas.itemconfig(scroll_frame_id, width=e.width)
        canvas.configure(scrollregion=canvas.bbox('all'))

    scroll_frame.bind('<Configure>', on_frame_config)
    canvas.bind('<Configure>', on_canvas_config)
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # enable mousewheel scrolling on Windows
    def _on_mousewheel(event):
        # event.delta positive on wheel up
        canvas.yview_scroll(int(-1*(event.delta/120)), 'units')

    canvas.bind_all('<MouseWheel>', _on_mousewheel)

    if not bookings:
        tk.Label(scroll_frame, text="No sessions parsed.", bg="#ededed").pack(pady=6)
        # show raw file contents for debugging
        try:
            with open(path, 'r', encoding='utf-8') as f:
                raw = f.readlines()
        except Exception as e:
            raw = [f"(failed to read file: {e})"]
        tk.Label(scroll_frame, text=f"Raw {len(raw)} lines from {os.path.basename(path)}:", bg="#ededed").pack(pady=(6,2))
        for i, line in enumerate(raw, start=1):
            # show repr of each line so unprintable chars are visible
            tk.Label(scroll_frame, text=f"{i}: {repr(line.strip())}", bg="#ededed", anchor='w', justify='left').pack(fill=tk.X, padx=8)
    else:
        def rebuild(new_bookings=None):
            # clear scroll_frame
            for w in scroll_frame.winfo_children():
                w.destroy()
            bs = bookings if new_bookings is None else new_bookings
            for i, b in enumerate(bs):
                outer = tk.Frame(scroll_frame, bg="#ededed")
                outer.pack(padx=20, pady=10, fill=tk.X)
                def on_edit(idx):
                    open_edit_dialog(idx)
                def on_delete(idx):
                    confirm = messagebox.askyesno("Delete", "Delete this booking?")
                    if not confirm:
                        return
                    bs.pop(idx)
                    write_bookings(path, bs)
                    rebuild(bs)
                card = make_card(outer, b, i, on_edit, on_delete)
                card.config(bd=0)
                card.pack(padx=6, pady=6, fill=tk.X)

        def open_edit_dialog(idx):
            b = bookings[idx]
            dlg = tk.Toplevel(root)
            dlg.title("Edit Booking")
            dlg.geometry("420x300")
            frm = tk.Frame(dlg)
            frm.pack(padx=12, pady=8, fill=tk.BOTH, expand=True)

            tk.Label(frm, text="Driver's name").grid(row=0, column=0, sticky=tk.W)
            e_name = tk.Entry(frm)
            e_name.grid(row=0, column=1, sticky=tk.EW)
            e_name.insert(0, b.get('name',''))

            tk.Label(frm, text="Car plate").grid(row=1, column=0, sticky=tk.W)
            e_plate = tk.Entry(frm)
            e_plate.grid(row=1, column=1, sticky=tk.EW)
            e_plate.insert(0, b.get('plate',''))

            tk.Label(frm, text="Time").grid(row=2, column=0, sticky=tk.W)
            # use same options as booking_time.py
            time_options = [
                "10.00am - 12.00pm",
                "1.00pm - 5.00pm",
                "6.00pm - 8.00pm",
            ]
            time_var = tk.StringVar(value=b.get('time', time_options[0]))
            time_menu = tk.OptionMenu(frm, time_var, *time_options)
            time_menu.grid(row=2, column=1, sticky=tk.EW)

            tk.Label(frm, text="Place").grid(row=3, column=0, sticky=tk.W)
            place_options = [
                "Motorsport Batu Kawan",
                "Motorsport Georgetown",
                "Motorsport Kulim",
            ]
            place_var = tk.StringVar(value=b.get('place', place_options[0]))
            place_menu = tk.OptionMenu(frm, place_var, *place_options)
            place_menu.grid(row=3, column=1, sticky=tk.EW)

            # phone is derived from place but allow manual override
            PLACE_PHONES = {
                "Motorsport Batu Kawan": "04-123 4567",
                "Motorsport Georgetown": "04-555 7890",
                "Motorsport Kulim": "04-987 6543",
            }
            tk.Label(frm, text="Contact number").grid(row=4, column=0, sticky=tk.W)
            e_phone = tk.Entry(frm)
            e_phone.grid(row=4, column=1, sticky=tk.EW)
            # default to mapping based on current place, or existing stored phone
            e_phone.insert(0, b.get('phone', PLACE_PHONES.get(b.get('place',''), '')))

            def _sync_phone(*_):
                e_phone.delete(0, tk.END)
                e_phone.insert(0, PLACE_PHONES.get(place_var.get(), ''))

            try:
                place_var.trace_add('write', _sync_phone)
            except Exception:
                place_var.trace('w', lambda *a: _sync_phone())

            frm.columnconfigure(1, weight=1)

            def save_edit():
                bookings[idx]['name'] = e_name.get().strip()
                bookings[idx]['plate'] = e_plate.get().strip()
                bookings[idx]['time'] = time_var.get().strip()
                bookings[idx]['place'] = place_var.get().strip()
                bookings[idx]['phone'] = e_phone.get().strip()
                write_bookings(path, bookings)
                dlg.destroy()
                rebuild(bookings)

            btn = tk.Button(dlg, text="Save", command=save_edit)
            btn.pack(pady=8)

        rebuild()

    root.mainloop()


if __name__ == '__main__':
    main()
