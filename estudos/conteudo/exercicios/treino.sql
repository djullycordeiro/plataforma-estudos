-- O banco de treino: uma papelaria inventada. Ele nasce de novo a cada vez que você roda um exercício.

CREATE TABLE clientes (
  id     INTEGER PRIMARY KEY,
  nome   TEXT NOT NULL,
  cidade TEXT,                       -- pode estar vazia
  desde  TEXT NOT NULL
);
CREATE TABLE produtos (
  id        INTEGER PRIMARY KEY,
  nome      TEXT NOT NULL,
  categoria TEXT NOT NULL,
  preco     REAL NOT NULL,
  estoque   INTEGER NOT NULL
);
CREATE TABLE pedidos (
  id         INTEGER PRIMARY KEY,
  cliente_id INTEGER NOT NULL REFERENCES clientes(id),
  dia        TEXT NOT NULL,
  situacao   TEXT NOT NULL           -- entregue, aberto ou cancelado
);
CREATE TABLE itens (
  pedido_id  INTEGER NOT NULL REFERENCES pedidos(id),
  produto_id INTEGER NOT NULL REFERENCES produtos(id),
  quantidade INTEGER NOT NULL,
  preco      REAL NOT NULL,          -- o preço no dia da compra
  PRIMARY KEY (pedido_id, produto_id)
);
CREATE TABLE setores (
  id   INTEGER PRIMARY KEY,
  nome TEXT NOT NULL
);
CREATE TABLE funcionarios (
  id       INTEGER PRIMARY KEY,
  nome     TEXT NOT NULL,
  setor_id INTEGER REFERENCES setores(id),
  salario  REAL NOT NULL,
  chefe_id INTEGER REFERENCES funcionarios(id)
);

INSERT INTO clientes VALUES
  (1, 'Ana', 'Natal', '2025-02-10'), (2, 'Bruno', 'Maceió', '2025-03-05'), (3, 'Carla', 'Natal', '2025-07-21'),
  (4, 'Diego', NULL, '2025-09-02'), (5, 'Elisa', 'Aracaju', '2025-11-18'), (6, 'Fábio', 'Salvador', '2026-01-09'),
  (7, 'Gabi', 'Maceió', '2026-02-14'), (8, 'Hugo', NULL, '2026-04-30');
INSERT INTO produtos VALUES
  (1, 'Caderno', 'papel', 24.9, 40), (2, 'Caneta azul', 'escrita', 2.5, 200), (3, 'Lápis', 'escrita', 1.2, 350),
  (4, 'Mochila', 'acessórios', 149.9, 8), (5, 'Estojo', 'acessórios', 32.0, 0), (6, 'Marca-texto', 'escrita', 6.8, 75),
  (7, 'Agenda', 'papel', 45.0, 12), (8, 'Bloco de notas', 'papel', 8.5, 60), (9, 'Régua', 'acessórios', 4.0, 90),
  (10, 'Caneta-tinteiro', 'escrita', 89.0, 3);
INSERT INTO pedidos VALUES
  (1, 1, '2026-01-12', 'entregue'), (2, 2, '2026-01-20', 'entregue'), (3, 1, '2026-02-03', 'cancelado'),
  (4, 3, '2026-02-17', 'entregue'), (5, 5, '2026-03-02', 'entregue'), (6, 2, '2026-03-15', 'entregue'),
  (7, 1, '2026-03-28', 'entregue'), (8, 6, '2026-04-06', 'aberto'), (9, 3, '2026-04-19', 'entregue'),
  (10, 5, '2026-05-08', 'cancelado'), (11, 1, '2026-05-22', 'aberto'), (12, 2, '2026-05-30', 'aberto');
INSERT INTO itens VALUES
  (1, 1, 2, 22.0), (1, 2, 10, 2.5), (2, 4, 1, 139.9), (2, 3, 6, 1.0), (3, 7, 1, 45.0), (4, 1, 1, 24.9), (4, 6, 3, 6.5),
  (4, 9, 1, 4.0), (5, 7, 2, 42.0), (6, 2, 20, 2.3), (6, 8, 4, 8.5), (7, 4, 1, 149.9), (7, 5, 1, 32.0), (8, 1, 5, 23.5),
  (9, 6, 2, 6.8), (9, 3, 12, 1.2), (10, 5, 2, 32.0), (11, 7, 1, 45.0), (11, 2, 5, 2.5), (12, 8, 2, 8.5);
INSERT INTO setores VALUES (1, 'Vendas'), (2, 'Estoque'), (3, 'Financeiro'), (4, 'Site');
INSERT INTO funcionarios VALUES
  (1, 'Rita', 1, 5200, NULL), (2, 'Saulo', 1, 2400, 1), (3, 'Tina', 1, 2800, 1), (4, 'Ulisses', 2, 3600, 1),
  (5, 'Vera', 2, 2100, 4), (6, 'Wagner', 2, 2300, 4), (7, 'Ximena', 3, 4100, 1), (8, 'Yara', 3, 3300, 7),
  (9, 'Zeca', NULL, 1900, 1);
