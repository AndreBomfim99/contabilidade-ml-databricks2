import os
from databricks import sql
from dotenv import load_dotenv

load_dotenv()

def get_databricks_connection():
    """
    Cria e retorna conexão com Databricks.
    
    Returns:
        connection: Objeto de conexão Databricks
    """
    try:
        connection = sql.connect(
            server_hostname=os.getenv("DATABRICKS_SERVER_HOSTNAME"),
            http_path=os.getenv("DATABRICKS_HTTP_PATH"),
            access_token=os.getenv("DATABRICKS_TOKEN")
        )
        return connection
    except Exception as e:
        print(f" Erro ao conectar: {e}")
        return None

def execute_query(query):
    """
    Executa query SQL no Databricks e retorna resultados.
    
    Args:
        query (str): Query SQL para executar
        
    Returns:
        list: Lista de dicionários com resultados
    """
    conn = get_databricks_connection()
    
    if not conn:
        return None
    
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        
        columns = [desc[0] for desc in cursor.description]
        
        rows = cursor.fetchall()
        
        results = [dict(zip(columns, row)) for row in rows]
        
        cursor.close()
        conn.close()
        
        return results
        
    except Exception as e:
        print(f"Erro ao executar query: {e}")
        if conn:
            conn.close()
        return None

def test_connection():
    """Testa conexão com Databricks."""
    print(" testando conexão com databricks")
    
    query = "SELECT COUNT(*) as total FROM finance_silver.transacoes_silver"
    results = execute_query(query)
    
    if results:
        print(f" Conexão Ok")
        print(f" Total de transações: {results[0]['total']}")
        return True
    else:
        print(" Falha na conexão")
        return False

if __name__ == "__main__":
    test_connection()