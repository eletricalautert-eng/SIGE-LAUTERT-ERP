"""
SIGE-LAUTERT ERP
Controller de Clientes
"""

from app.database import Database
from app.models.cliente_model import Cliente
from app.models.cliente_repository import ClienteRepository


class ClienteController:

    def __init__(self):

        self.db = Database()
        self.db.connect()

        self.repository = ClienteRepository()

    # ---------------------------------------------------------

    def proximo_codigo(self) -> str:

        sql = """
        SELECT codigo
        FROM clientes
        ORDER BY id DESC
        LIMIT 1
        """

        ultimo = self.db.query_one(sql)

        if ultimo is None:
            return "ELCLI-000001"

        numero = int(ultimo["codigo"].split("-")[1])

        numero += 1

        return f"ELCLI-{numero:06d}"

    # ---------------------------------------------------------

    def salvar(self, cliente: Cliente):

        return self.repository.inserir(cliente)

    # ---------------------------------------------------------

    def listar(self):

        return self.repository.listar()

    # ---------------------------------------------------------

    def buscar_por_codigo(self, codigo):

        return self.repository.buscar_por_codigo(codigo)


# ===========================================================
# TESTE DO CONTROLLER
# ===========================================================

if __name__ == "__main__":

    controller = ClienteController()

    cliente = Cliente()

    cliente.codigo = controller.proximo_codigo()

    cliente.nome = "CLIENTE TESTE"

    cliente.telefone = "(51)99999-9999"

    cliente.email = "teste@teste.com"

    novo_id = controller.salvar(cliente)

    print(f"Cliente gravado com ID {novo_id}")

    print("\nLista de Clientes:\n")

    for item in controller.listar():

        print(item["codigo"], "-", item["nome"])