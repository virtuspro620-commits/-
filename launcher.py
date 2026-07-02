import customtkinter as ctk
import json
import os
from tkinter import messagebox
from datetime import datetime

APP_NAME = "BetaLauncher"
SETTINGS_FILE = "settings.json"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Launcher(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry("1100x700")

        self.load_settings()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_left_panel()
        self.create_right_panel()

        self.load_news()

    def create_left_panel(self):
        frame = ctk.CTkFrame(self, width=280)
        frame.grid(row=0, column=0, sticky="ns", padx=10, pady=10)

        ctk.CTkLabel(
            frame,
            text="BETA LAUNCHER",
            font=("Arial", 26, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(frame, text="Ник").pack()

        self.nick_entry = ctk.CTkEntry(frame)
        self.nick_entry.pack(fill="x", padx=15)
        self.nick_entry.insert(
            0,
            self.settings.get("nickname", "Player")
        )

        ctk.CTkLabel(frame, text="Версия").pack(pady=(15, 0))

        self.version_box = ctk.CTkComboBox(
            frame,
            values=[
                "Beta 1.7.3",
                "Alpha 1.2.6",
                "Release 1.5.2",
                "Release 1.8.9"
            ]
        )
        self.version_box.pack(fill="x", padx=15)
        self.version_box.set(
            self.settings.get("version", "Beta 1.7.3")
        )

        ctk.CTkLabel(frame, text="RAM").pack(pady=(15, 0))

        self.ram_box = ctk.CTkComboBox(
            frame,
            values=[
                "512 MB",
                "1024 MB",
                "2048 MB",
                "4096 MB"
            ]
        )
        self.ram_box.pack(fill="x", padx=15)
        self.ram_box.set(
            self.settings.get("ram", "2048 MB")
        )

        self.progress = ctk.CTkProgressBar(frame)
        self.progress.pack(fill="x", padx=15, pady=20)
        self.progress.set(0)

        ctk.CTkButton(
            frame,
            text="Сохранить",
            command=self.save_settings
        ).pack(fill="x", padx=15, pady=5)

        ctk.CTkButton(
            frame,
            text="Играть",
            height=50,
            command=self.launch_game
        ).pack(fill="x", padx=15, pady=10)

    def create_right_panel(self):
        frame = ctk.CTkFrame(self)
        frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        frame.grid_rowconfigure(3, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            frame,
            text="Новости",
            font=("Arial", 24, "bold")
        ).grid(row=0, column=0, pady=10)

        self.news_box = ctk.CTkTextbox(frame, height=200)
        self.news_box.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=10
        )

        ctk.CTkLabel(
            frame,
            text="Лог запуска",
            font=("Arial", 18, "bold")
        ).grid(row=2, column=0, pady=10)

        self.log_box = ctk.CTkTextbox(frame)
        self.log_box.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(0, 10)
        )

    def log(self, text):
        time = datetime.now().strftime("%H:%M:%S")
        self.log_box.insert("end", f"[{time}] {text}\n")
        self.log_box.see("end")

    def load_news(self):
        if os.path.exists("news.txt"):
            with open(
                "news.txt",
                "r",
                encoding="utf-8"
            ) as f:
                self.news_box.insert("1.0", f.read())
        else:
            self.news_box.insert(
                "1.0",
                "Файл news.txt не найден."
            )

    def load_settings(self):
        if os.path.exists(SETTINGS_FILE):
            with open(
                SETTINGS_FILE,
                "r",
                encoding="utf-8"
            ) as f:
                self.settings = json.load(f)
        else:
            self.settings = {}

    def save_settings(self):
        data = {
            "nickname": self.nick_entry.get(),
            "version": self.version_box.get(),
            "ram": self.ram_box.get()
        }

        with open(
            SETTINGS_FILE,
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

        messagebox.showinfo(
            "Успех",
            "Настройки сохранены"
        )

    def launch_game(self):

        self.save_settings()

        self.progress.set(0.2)
        self.log("Проверка настроек")

        self.progress.set(0.4)
        self.log("Проверка версии")

        self.progress.set(0.6)
        self.log("Подготовка Java")

        self.progress.set(0.8)
        self.log("Подготовка Minecraft")

        self.progress.set(1.0)
        self.log("Игра готова к запуску")

        messagebox.showinfo(
            "Лаунчер",
            "Здесь позже будет запуск Minecraft"
        )

if __name__ == "__main__":
    app = Launcher()
    app.mainloop()
