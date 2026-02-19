import os
from dotenv import load_dotenv 
from sqlalchemy import create_engine
load_dotenv()
import pandas as pd
import matplotlib.pyplot as plt

engine = create_engine(
    f"postgresql+psycopg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

os.makedirs("assets", exist_ok=True)

def productos_mas_vendidos(engine):

     #Productos más vendidos

    query = """
        SELECT
        producto,
        SUM(ingresos) AS total_ingresos
        FROM ventas
        GROUP BY ventas.producto
        ORDER BY total_ingresos DESC
        LIMIT 5;
        """

    df_productos = pd.read_sql_query(query, engine)
    plt.figure(figsize=(8, 4))
    df_productos.plot(kind='bar', x='producto', y='total_ingresos', legend=False)
    plt.title('Top 5 de productos Más Vendidos')
    plt.xlabel('Producto')
    plt.ylabel('Ingresos')
    plt.tight_layout()  
    plt.savefig('assets/productos_mas_vendidos.png')
    plt.close()


def ventas_por_pais (engine):

    #Ventas por pais
    query = """
        SELECT 
        pais,
        SUM(ingresos) AS ingresos_pais
        FROM ventas
        GROUP BY pais
        ORDER BY ingresos_pais DESC
        LIMIT 5;

    """
    df_ciudad = pd.read_sql_query(query, engine)
    plt.figure(figsize=(8, 4))
    df_ciudad.plot(kind='bar', x='pais', y='ingresos_pais', legend=False)
    plt.title('Ventas por Pais')
    plt.xlabel('pais')
    plt.ylabel('Ingresos')
    plt.tight_layout()  
    plt.savefig('assets/ventas_por_pais.png')
    plt.close()

if __name__ == "__main__":
    productos_mas_vendidos(engine)
    ventas_por_pais(engine)