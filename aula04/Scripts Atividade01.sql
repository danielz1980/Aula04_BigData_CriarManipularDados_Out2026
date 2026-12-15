SELECT * FROM materiais_construcao ORDER BY produto ASC;

SELECT produto, preco FROM materiais_construcao;

SELECT * FROM materiais_construcao WHERE categoria = 'cimento' ORDER BY produto ASC;

SELECT * FROM materiais_construcao WHERE preco > 200 ORDER BY preco ASC;

SELECT * FROM materiais_construcao WHERE quantidade_vendida > 3000 AND categoria = 'cimento'
ORDER BY quantidade_vendida ASC;

SELECT * FROM materiais_construcao WHERE fornecedor IN ('local', 'votoran')
ORDER BY fornecedor ASC;