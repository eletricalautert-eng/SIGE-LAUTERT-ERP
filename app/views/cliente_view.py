"""
SIGE-LAUTERT ERP
Tela de Cadastro de Clientes
"""

import customtkinter as ctk

from app.controllers.cliente_controller import ClienteController
from app.models.cliente_model import Cliente


class ClienteView(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.controller = ClienteController()

        self.pack(fill="both", expand=True, padx=20, pady=20)

        self.criar_componentes()

    # ---------------------------------------------------------

    def criar_componentes(self):

        titulo = ctk.CTkLabel(
            self,
            text="Cadastro de Clientes",
            font=("Arial", 22, "bold")
        )

        titulo.pack(pady=15)

        self.codigo = ctk.CTkEntry(self, width=180)
        self.codigo.insert(0, self.controller.proximo_codigo())

        self.nome = ctk.CTkEntry(
            self,
            width=500,
            placeholder_text="Nome do Cliente"
        )

        self.telefone = ctk.CTkEntry(
            self,
            width=250,
            placeholder_text="Telefone"
        )

        self.email = ctk.CTkEntry(
            self,
            width=350,
            placeholder_text="E-mail"
        )

        self.codigo.pack(pady=5)
        self.nome.pack(pady=5)
        self.telefone.pack(pady=5)
        self.email.pack(pady=5)

        salvar = ctk.CTkButton(
            self,
            text="Salvar Cliente",
            command=self.salvar
        )

        salvar.pack(pady=20)

    # ---------------------------------------------------------

    def salvar(self):

        cliente = Cliente()

        cliente.codigo = self.codigo.get()

        cliente.nome = self.nome.get()

        cliente.telefone = self.telefone.get()

        cliente.email = self.email.get()

        self.controller.salvar(cliente)

        self.nome.delete(0, "end")
        self.telefone.delete(0, "end")
        self.email.delete(0, "end")

        self.codigo.delete(0, "end")
        self.codigo.insert(0, self.controller.proximo_codigo())