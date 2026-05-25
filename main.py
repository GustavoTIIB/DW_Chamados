import pandas as pd
from sqlalchemy import create_engine

# Configuração de acesso ao banco do GLPI
usuario = 'root'
senha = 'sua_senha_segura'
host = 'localhost' # o IP do servidor onde o GLPI está hospedado
porta = 3306 # porta padrão do MariaDB/MySQL
nome_do_banco = 'glpi' # nome do database do GLPI

# String de conexao (Connection String)
conexao_str = f"mysql+mysqlconnector://{usuario}:{senha}@{host}:{porta}/{nome_do_banco}"

try:

    engine = create_engine(conexao_str)

    tablea = 'glpi_computers'
    query = f"SHOW TABLES;"

    df = pd.read_sql(query, con=engine)

    print(df.head())

except Exception as e:
    print(f"Erro ao conectar ou importas os dados: {e}")