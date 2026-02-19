
import os
import pandas as pd
from dotenv import load_dotenv 
from sqlalchemy import create_engine

load_dotenv()

def load_to_postgres(df, table_name):
    engine = create_engine(
        f"postgresql+psycopg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
        )

   
    df.to_sql(table_name, engine, if_exists='replace', index=False)

    print(f"Datos cargados en la tabla {table_name} exitosamente")
