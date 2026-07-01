"""
SIGE-LAUTERT ERP
Modelo de Cliente
"""

from dataclasses import dataclass


@dataclass
class Cliente:

    id: int | None = None

    codigo: str = ""

    tipo_pessoa: str = "PF"

    nome: str = ""

    cpf_cnpj: str = ""

    rg_ie: str = ""

    telefone: str = ""

    whatsapp: str = ""

    email: str = ""

    cep: str = ""

    endereco: str = ""

    numero: str = ""

    complemento: str = ""

    bairro: str = ""

    cidade: str = ""

    estado: str = "RS"

    observacoes: str = ""

    status: str = "ATIVO"