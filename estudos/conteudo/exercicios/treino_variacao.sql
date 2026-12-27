-- Os outros dados, que não aparecem na página. Servem para descobrir resposta escrita à mão.
INSERT INTO clientes VALUES (9, 'Iara', 'Natal', '2026-05-01'), (10, 'João', 'Fortaleza', '2026-05-02'), (11, 'Lia', NULL, '2024-12-01');
INSERT INTO produtos VALUES (11, 'Compasso', 'acessórios', 18.0, 0), (12, 'Papel sulfite', 'papel', 29.9, 25), (13, 'Tesoura', 'corte', 15.5, 30);
INSERT INTO pedidos VALUES (13, 9, '2026-05-31', 'entregue'), (14, 9, '2026-06-02', 'entregue'), (15, 4, '2026-03-11', 'entregue');
INSERT INTO itens VALUES (13, 12, 3, 29.9), (13, 4, 2, 149.9), (14, 13, 1, 15.5), (15, 2, 40, 2.4), (15, 10, 1, 89.0);
INSERT INTO setores VALUES (5, 'Entregas');
INSERT INTO funcionarios VALUES (10, 'Alba', 5, 2600, 4), (11, 'Beto', 1, 6100, NULL), (12, 'Cora', 2, 9000, 11);
UPDATE produtos SET preco = 7.0 WHERE id = 2;
UPDATE clientes SET cidade = 'Aracaju' WHERE id = 7;
