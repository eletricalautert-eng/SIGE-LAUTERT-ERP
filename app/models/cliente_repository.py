"""
SIGE-LAUTERT ERP
Repositório de Clientes
"""

from app.database import Database
from app.models.cliente_model import Cliente


class ClienteRepository:

    def __init__(self):

        self.db = Database()

        self.db.connect()

    # --------------------------------------------------

    def inserir(self, cliente: Cliente):

        sql = """
        INSERT INTO clientes (

            codigo,
            tipo_pessoa,
            nome,
            cpf_cnpj,
            rg_ie,
            telefone,
            whatsapp,
            email,
            cep,
            endereco,
            numero,
            complemento,
            bairro,
            cidade,
            estado,
            observacoes,
            status

        )

        VALUES (

            ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?

        )
        """

        parametros = (

            cliente.codigo,
            cliente.tipo_pessoa,
            cliente.nome,
            cliente.cpf_cnpj,
            cliente.rg_ie,
            cliente.telefone,
            cliente.whatsapp,
            cliente.email,
            cliente.cep,
            cliente.endereco,
            cliente.numero,
            cliente.complemento,
            cliente.bairro,
            cliente.cidade,
            cliente.estado,
            cliente.observacoes,
            cliente.status

        )

        return self.db.execute_return_id(sql, parametros)

    # --------------------------------------------------

    def listar(self):

        sql = """
        SELECT *
        FROM clientes
        ORDER BY nome
        """

        return self.db.query(sql)

    # --------------------------------------------------

    def buscar_por_codigo(self, codigo):

        sql = """
        SELECT *
        FROM clientes
        WHERE codigo = ?
        """

        return self.db.query_one(sql, (codigo,))