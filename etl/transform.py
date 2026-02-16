import pandas as pd

def transform_ventas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Transforma los datos de ventas, limpiando y preparando el DataFrame para su análisis.
    """

    # Normalizar nombres de columnas
    df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Convertir fechas
    df["fecha_pedido"] = pd.to_datetime(df["fecha_pedido"])

    # Eliminar valores nulos
    df = df.dropna()

    # Métricas de negocio
    df["ingresos"] = df["unidades"] * df["precio_unitario"]
    df["margen"] = df["ingresos"] - df["importe_coste_total"]

    print("Transformación completada")

    return df
