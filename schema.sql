DROP TABLE IF EXISTS reservas;
DROP TABLE IF EXISTS pizzas;

CREATE TABLE pizzas (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    nome          TEXT    NOT NULL,
    descricao     TEXT    NOT NULL,
    preco         REAL    NOT NULL,
    categoria     TEXT    NOT NULL CHECK (categoria IN ('tradicionais','especiais','doces','bebidas')),
    imagem        TEXT,
    tag           TEXT,
    tag_destaque  INTEGER DEFAULT 0
);

CREATE TABLE reservas (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    nome         TEXT NOT NULL,
    telefone     TEXT NOT NULL,
    pessoas      TEXT,
    observacoes  TEXT,
    criado_em    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);