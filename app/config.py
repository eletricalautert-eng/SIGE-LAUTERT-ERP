"""
SIGE-LAUTERT ERP
Configurações Gerais
"""

from pathlib import Path

# -------------------------------------------------------
# Diretórios
# -------------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent

DATABASE_DIR = ROOT_DIR / "database"

BACKUP_DIR = ROOT_DIR / "backup"

REPORTS_DIR = ROOT_DIR / "reports"

DOCS_DIR = ROOT_DIR / "docs"

TEMPLATES_DIR = ROOT_DIR / "templates"

# -------------------------------------------------------
# Banco
# -------------------------------------------------------

DATABASE_FILE = DATABASE_DIR / "SIGE_LAUTERT.db"

SCHEMA_FILE = DATABASE_DIR / "schema.sql"

# -------------------------------------------------------
# Empresa
# -------------------------------------------------------

EMPRESA = "Elétrica Lautert Engenharia"

SIGLA = "SIGE-LAUTERT ERP"

VERSAO = "0.2.0"

# -------------------------------------------------------
# Margens padrão
# -------------------------------------------------------

MARGEM_MATERIAIS = 20

MARGEM_SERVICOS = 30