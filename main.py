"""
SIGE-LAUTERT ERP
Arquivo principal
"""

import customtkinter as ctk

from app.config import SIGLA, VERSAO
from app.database import create_database
from app.views.cliente_view import ClienteView


class App(ctk.CTk):

    def __init__(self):

        super().__init__()

        create_database()

        self.title(f"{SIGLA} - v{VERSAO}")

        self.geometry("900x650")

        self.minsize(900, 650)

        ctk.set_appearance_mode("System")

        ctk.set_default_color_theme("blue")

        ClienteView(self)


if __name__ == "__main__":

    app = App()

    app.mainloop()