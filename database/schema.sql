PRAGMA foreign_keys = ON;

-- ==========================================================
-- TABELA DE CLIENTES
-- ==========================================================

CREATE TABLE IF NOT EXISTS clientes (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    codigo TEXT NOT NULL UNIQUE,

    tipo_pessoa TEXT NOT NULL DEFAULT 'PF',

    nome TEXT NOT NULL,

    cpf_cnpj TEXT,

    rg_ie TEXT,

    telefone TEXT,

    whatsapp TEXT,

    email TEXT,

    cep TEXT,

    endereco TEXT,

    numero TEXT,

    complemento TEXT,

    bairro TEXT,

    cidade TEXT,

    estado TEXT DEFAULT 'RS',

    observacoes TEXT,

    status TEXT NOT NULL DEFAULT 'ATIVO',

    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    data_alteracao TIMESTAMP

);

CREATE INDEX IF NOT EXISTS idx_cliente_nome
ON clientes(nome);

CREATE INDEX IF NOT EXISTS idx_cliente_codigo
ON clientes(codigo);

CREATE INDEX IF NOT EXISTS idx_cliente_documento
ON clientes(cpf_cnpj);