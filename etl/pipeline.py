from extract import extract_ventas
from transform import transform_ventas
from load import load_to_postgres

def run_pipeline():

    df_raw = extract_ventas("data/ventas_raw.xlsx")
    df_clean = transform_ventas(df_raw)
    load_to_postgres(df_clean, "ventas_staging")

if __name__ == "__main__":
    run_pipeline()