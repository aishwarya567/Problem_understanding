from datetime import datetime, date
import tkinter as tk
from tkinter import ttk


class CountdownApp:
    def __init__(self, master):
        self.master = master
        master.title("Marriage Countdown")
        master.resizable(False, False)

        frm = ttk.Frame(master, padding=16)
        frm.grid()

        ttk.Label(frm, text="Marriage date (YYYY-MM-DD):").grid(column=0, row=0, sticky="w")
        self.date_var = tk.StringVar()
        self.date_entry = ttk.Entry(frm, width=16, textvariable=self.date_var)
        self.date_entry.grid(column=0, row=1, sticky="w")
        # sensible default (change as needed)
        self.date_var.set((date.today().replace(year=date.today().year + 1)).isoformat())

        self.set_btn = ttk.Button(frm, text="Set Date", command=self.set_date)
        self.set_btn.grid(column=1, row=1, padx=(8,0))

        self.result_label = ttk.Label(frm, text="Enter a date and click Set Date", font=(None, 14))
        self.result_label.grid(column=0, row=2, columnspan=2, pady=(12,0))

        self.target_date = None
        self._job = None

        # allow Enter key to set date
        self.date_entry.bind("<Return>", lambda e: self.set_date())

    def set_date(self):
        txt = self.date_var.get().strip()
        try:
            self.target_date = datetime.strptime(txt, "%Y-%m-%d").date()
        except Exception:
            self.result_label.config(text="Invalid date format. Use YYYY-MM-DD.")
            return

        self.update_display()

    def update_display(self):
        if self._job:
            self.master.after_cancel(self._job)

        today = date.today()
        if not self.target_date:
            self.result_label.config(text="No target date set.")
            return

        delta = (self.target_date - today).days
        if delta > 1:
            text = f"{delta} days left until the marriage date." 
        elif delta == 1:
            text = "1 day left — almost there!"
        elif delta == 0:
            text = "Today is the marriage day — congratulations!"
        else:
            text = f"Date passed {(abs(delta))} days ago."

        self.result_label.config(text=text)

        # update once per day at midnight would be ideal; for simplicity update every 60 seconds
        self._job = self.master.after(60_000, self.update_display)


def main():
    root = tk.Tk()
    style = ttk.Style(root)
    try:
        style.theme_use('clam')
    except Exception:
        pass
    app = CountdownApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
