from tkinter import *
from tkinter import messagebox
from datetime import datetime

from alarm import Alarm


class AlarmClockUI:
    def __init__(self):
        self.alarm = Alarm()

        self.window = Tk()
        self.window.title("Alarm Clock App")
        self.window.geometry("400x300")
        self.window.resizable(False, False)

        self.create_widgets()
        self.update_time()

    def create_widgets(self):
        self.time_label = Label(
            self.window,
            text="00:00:00",
            font=("Tahoma", 32)
        )
        self.time_label.pack()

        Label(self.window, text="Hour").pack()

        self.hour_entry = Entry(self.window)
        self.hour_entry.pack()

        Label(self.window, text="Minute").pack()

        self.minute_entry = Entry(self.window)
        self.minute_entry.pack()

        Button(
            self.window,
            text="Set Alarm",
            command=self.set_alarm
        ).pack()

        self.alarm_status_label = Label(
            self.window,
            text="No alarm has been set"
        )
        self.alarm_status_label.pack()


    def update_time(self):
        current_time = datetime.now()

        self.time_label.config(
            text=current_time.strftime("%H:%M:%S")
        )

        if self.alarm.is_alarm_time():
            messagebox.showinfo(
                "Alarm",
                "Your alarm has happened!"
            )

            self.alarm_status_label.config(
                text="No alarm has been set"
            )

        self.window.after(
            1000,
            self.update_time
        )


    def set_alarm(self):
        try:
            hour = int(self.hour_entry.get())
            minute = int(self.minute_entry.get())

            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError

            self.alarm.set_alarm(hour, minute)

            self.alarm_status_label.config(
                text=f"Alarm set for {hour:02}:{minute:02}"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Please enter a valid hour (0-23) and minute (0-59)."
            )


    def run(self):
        self.window.mainloop()