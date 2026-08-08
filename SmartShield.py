import tkinter as tk
from tkinter import messagebox
import platform
import socket

APP_NAME = "Smart Shield Antivirus"


class SmartShield(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry("900x620")
        self.resizable(False, False)
        self.configure(bg="#f4f6f8")

        self.days_left = 7
        self.number_value = tk.StringVar()

        self.build_ui()

    def build_ui(self):
        header = tk.Frame(self, bg="#1f2937", height=90)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🛡 Smart Shield",
            font=("Segoe UI", 25, "bold"),
            fg="white",
            bg="#1f2937"
        ).place(x=30, y=15)

        tk.Label(
            header,
            text="Antivirus Simulator",
            font=("Segoe UI", 11),
            fg="#d1d5db",
            bg="#1f2937"
        ).place(x=33, y=55)

        tk.Label(
            self,
            text=f"Trial Mode • {self.days_left} days remaining • Simulation",
            font=("Segoe UI", 11),
            bg="#f4f6f8",
            fg="#374151"
        ).pack(pady=15)

        self.make_button(
            "🛡 Antivirus Center\nScan and Remove Threats",
            30, 130, self.antivirus
        )

        self.make_button(
            "🧹 Junk Cleaner\nRemove Temporary Files",
            240, 130, self.junk_cleaner
        )

        self.make_button(
            "🛠 Registry Optimizer\nSimulation Only",
            450, 130, self.registry_optimizer
        )

        self.make_button(
            "💻 System Information\nGet Computer Information",
            660, 130, self.system_information
        )

        self.make_keypad()

        self.make_button(
            "💙 Simulated BSOD",
            370, 330, self.simulated_bsod
        )

        self.make_button(
            "⚠ Trial Mode Alert",
            580, 330, self.trial_alert
        )

        self.make_button(
            "🐶 Rover Desktop Assistant",
            370, 430, self.rover
        )

        self.make_button(
            "📰 Clutt News",
            580, 430, self.clutt_news
        )

        self.make_button(
            "❌ Exit Simulator",
            370, 530, self.destroy
        )

    def make_button(self, text, x, y, command):
        button = tk.Button(
            self,
            text=text,
            command=command,
            font=("Segoe UI", 10, "bold"),
            width=22,
            height=3,
            relief="flat",
            bg="white",
            fg="#111827",
            activebackground="#e5e7eb",
            cursor="hand2"
        )
        button.place(x=x, y=y)

    def make_keypad(self):
        frame = tk.LabelFrame(
            self,
            text="123 Numeric Keypad",
            font=("Segoe UI", 10, "bold"),
            bg="#f4f6f8",
            width=300,
            height=180
        )
        frame.place(x=30, y=300)

        entry = tk.Entry(
            frame,
            textvariable=self.number_value,
            font=("Consolas", 13),
            justify="center",
            width=25
        )
        entry.place(x=20, y=10)

        numbers = [
            ("1", 20, 45), ("2", 85, 45), ("3", 150, 45),
            ("4", 20, 80), ("5", 85, 80), ("6", 150, 80),
            ("7", 20, 115), ("8", 85, 115), ("9", 150, 115),
            ("0", 215, 80)
        ]

        for number, x, y in numbers:
            tk.Button(
                frame,
                text=number,
                width=4,
                command=lambda n=number: self.number_value.set(
                    self.number_value.get() + n
                )
            ).place(x=x, y=y)

        tk.Button(
            frame,
            text="Clear",
            width=5,
            command=lambda: self.number_value.set("")
        ).place(x=215, y=115)

    def antivirus(self):
        messagebox.showwarning(
            "Threat Detected",
            "Scanning revealed 7 simulated threats.\n\n"
            "Adware Found\n"
            "Level: Critical\n\n"
            "No real files are modified."
        )

    def junk_cleaner(self):
        messagebox.showinfo(
            "Junk Cleaner",
            "Scan Result\n\n"
            "708 simulated junk files found.\n"
            "Potential space recovered: 371.98 MB.\n\n"
            "This simulator does not delete real files."
        )

    def registry_optimizer(self):
        messagebox.showinfo(
            "Registry Optimizer",
            "Registry scan complete.\n\n"
            "42 simulated registry issues found.\n\n"
            "No actual Windows Registry changes were made."
        )

    def system_information(self):
        info = (
            f"Operating System:\n{platform.platform()}\n\n"
            f"Computer Name:\n{socket.gethostname()}\n\n"
            f"Python:\n{platform.python_version()}\n\n"
            f"Architecture:\n{platform.machine()}"
        )

        messagebox.showinfo("System Information", info)

    def simulated_bsod(self):
        bsod = tk.Toplevel(self)
        bsod.title("Smart Shield — Simulated Stop Error")
        bsod.geometry("800x500")
        bsod.configure(bg="#0755b5")
        bsod.grab_set()

        tk.Label(
            bsod,
            text=":(",
            font=("Segoe UI", 55),
            fg="white",
            bg="#0755b5"
        ).pack(anchor="w", padx=60, pady=(45, 0))

        tk.Label(
            bsod,
            text=(
                "Your PC ran into a problem and needs to restart.\n\n"
                "SIMULATED SMART SHIELD STOP ERROR\n\n"
                "Stop code: SMART_SHIELD_SIMULATION\n\n"
                "This is only a visual simulation.\n"
                "Windows has not crashed."
            ),
            font=("Segoe UI", 17),
            fg="white",
            bg="#0755b5",
            justify="left"
        ).pack(anchor="w", padx=65, pady=20)

        tk.Button(
            bsod,
            text="Return to Smart Shield",
            command=bsod.destroy,
            font=("Segoe UI", 11),
            padx=15,
            pady=8
        ).pack(anchor="w", padx=65)

    def trial_alert(self):
        messagebox.showwarning(
            "Alert — Trial Mode",
            f"Trial Mode\n\n"
            f"You are still running in Trial Mode.\n"
            f"You have {self.days_left} day(s) left!\n\n"
            f"This is a fictional Smart Shield simulator.\n\n"
            f"Upgrade      Not today"
        )

    def rover(self):
        messagebox.showinfo(
            "Special Offer",
            "Get Your Desktop Pet!\n\n"
            "Meet Rover Desktop Assistant!\n\n"
            "• Free\n"
            "• Fun desktop effects\n"
            "• Text-to-Speech\n"
            "• Fun facts and jokes\n"
            "• Friendly assistant\n\n"
            "Created by CYBER SOLDIER\n\n"
            "Get Now / Maybe Later"
        )

    def clutt_news(self):
        messagebox.showinfo(
            "News",
            "Remember Clutt Virus?\n\n"
            "Clutt (Clutter Destructive) is a fictional "
            "malware concept created by Cyber Soldier.\n\n"
            "Development was paused, but new ideas may "
            "bring the fictional project back soon.\n\n"
            "OK / Cancel"
        )


if __name__ == "__main__":
    app = SmartShield()
    app.mainloop()
