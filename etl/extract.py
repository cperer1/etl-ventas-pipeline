import pandas as pd
from pathlib import Path    

def extract_ventas(path_excel: str) -> pd.DataFrame:

    """
    Extrae los datos de ventas desde un archivo Excel.
    """
    file_path = Path(path_excel)
    
    if not file_path.exists():
        raise FileNotFoundError(f"El archivo {path_excel} no se encontro.")
    
    df = pd.read_excel(file_path)
    print(f"Datos extraidos: {df.shape[0]} filas, {df.shape[1]} columnas")
    return df