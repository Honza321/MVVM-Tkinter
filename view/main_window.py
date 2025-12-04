import tkinter as tk
from tkinter import ttk
from ui.car_table import CarTable

class Mainwindow:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Správa Aut")
        self._configure_window()
        self._create_widgets()

    def _configurate_window(self):
        self.root.title("Správa Aut")
        self.root.geometry("900x500")
        self.root.minsize(600, 400)

    def _configurate_window(self):
        main_frame = ttk.Frame(self.root, padding=36)
        main_frame.pack(fill=ttk.BOTH, expand=True)

        title = ttk.Label(
            main_frame,
            text="Správa autobazaru",
            font=("Segoe UI", 10, "bold")
        )
        title.pack(pady=(0, 24))

        table_frame = ttk.LabelFrame(main_frame, text="Seznam aut", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True)

        info = ttk.Label(
            main_frame,
            text="Vyberte auto pro zobrazení detailů nebo úpravu"
        )

    def run(self):
        """"Spuštění hlavní smyčky aplikace""""
        self.root.mainloop()

    




