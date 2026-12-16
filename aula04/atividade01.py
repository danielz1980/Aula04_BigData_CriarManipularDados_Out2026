import pandas as pd
from sqlalchemy import create_engine

host = 'localhost'  # IP 127.0.0.1
user = 'root'
password = ''
database = 'bd_aula15_out2026'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# ITEM 1: Consultando todos os registros da tabela
query1 = "SELECT * FROM materiais_construcao;"
df_materiais_query1 = pd.read_sql(query1, engine)
print(df_materiais_query1)

# ITEM 2: Exibindo apenas os nomes dos materiais e os preços
query2 = "SELECT produto, preco FROM materiais_construcao;"
df_materiais_query2 = pd.read_sql(query2, engine)
print(df_materiais_query2)

# ITEM 3: Exibindo apenas os materiais da categoria 'cimento'
query3 = "SELECT * FROM materiais_construcao WHERE categoria = 'cimento' ORDER BY produto ASC;"
df_materiais_query3 = pd.read_sql(query3, engine)
print(df_materiais_query3)

# ITEM 4: Exibindo os materiais com preço maior que 200
query4 = "SELECT * FROM materiais_construcao WHERE preco > 200 ORDER BY preco ASC;"
df_materiais_query4 = pd.read_sql(query4, engine)
print(df_materiais_query4)

# ITEM 5: Exibindo os materiais com quantidade_vendida acima de 3000 e da categoria 'cimento'
query5 = "SELECT * FROM materiais_construcao WHERE quantidade_vendida > 3000 " \
    "AND categoria = 'cimento' ORDER BY quantidade_vendida ASC;"
df_materiais_query5 = pd.read_sql(query5, engine)
print(df_materiais_query5)

# ITEM 6: Exibindo os materiais com fornecedor 'local' ou 'votoran'
query6 = "SELECT * FROM materiais_construcao WHERE fornecedor IN ('local', 'votoran') " \
    "ORDER BY fornecedor ASC;"
df_materiais_query6 = pd.read_sql(query6, engine)
print(df_materiais_query6)