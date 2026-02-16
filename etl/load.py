from sqlalchemy import create_engine
import pandas as pd

def load_to_postgres(df, table_name: str):
 engine = create_engine("postgresql://postgres:8516203@localhost:5432/ventas_etl")
   
 df.to_sql(table_name, engine, if_exists='replace', index=False)

 print(f"Datos cargados en la tabla {table_name} exitosamente")
