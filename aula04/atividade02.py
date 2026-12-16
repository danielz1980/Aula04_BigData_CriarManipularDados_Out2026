import pandas as pd
import numpy as np
from sqlalchemy import create_engine

host = 'localhost'  # IP 127.0.0.1
user = 'root'
password = ''
database = 'bd_aula15_out2026'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

# Consultando todos os registros da tabela
query1 = "SELECT * FROM planilha_moveis;"
df_moveis = pd.read_sql(query1, engine)
#print(df_moveis)

df_moveis['Preco Total'] = (df_moveis['Vendidos'] * df_moveis['Preco'])

# print('\n\nExibindo os valores totais dos produtos vendidos:')
# print(df_moveis)

array_preco_total = np.array(df_moveis['Preco Total'])

q1 = np.quantile(array_preco_total, 0.25)
q2 = np.quantile(array_preco_total, 0.50)
q3 = np.quantile(array_preco_total, 0.75)

print(f'\nQuartis')
print(f'Q1 (25%): R$ {q1:.2f}')
print(f'Q2 (50%): R$ {q2:.2f}')
print(f'Q3 (75%): R$ {q3:.2f}')

print('\nProdutos que obtiveram as menores vendas:')
print(f'\nValor máximo em que se concentram as menores vendas (Q1): R$ {q1:.2f}')
print(f'\n{df_moveis[df_moveis['Preco Total'] < q1]}')

print('\nProdutos que obtiveram as maiores vendas:')
print(f'\nValor mínimo em que se concentram as maiores vendas (Q3): R$ {q3:.2f}')
print(f'\n{df_moveis[df_moveis['Preco Total'] > q3]}')
