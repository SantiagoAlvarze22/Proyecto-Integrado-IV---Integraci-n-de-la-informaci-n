from typing import Dict

from pandas import DataFrame
from sqlalchemy.engine.base import Engine


def load(data_frames: Dict[str, DataFrame], database: Engine):
    """Load the dataframes into the sqlite database.

    Args:
        data_frames (Dict[str, DataFrame]): A dictionary with keys as the table names
        and values as the dataframes.
    """
    # TODO: Implementa esta función. Por cada DataFrame en el diccionario, debes
    # usar pandas.DataFrame.to_sql() para cargar el DataFrame en la base de datos
    # como una tabla.
    # Para el nombre de la tabla, utiliza las claves del diccionario `data_frames`.
    # print('sirve')

    #abre transacción 
    with database.begin() as connection:

        #Recorre el diccionario
        for table_name, df in data_frames.items():

            #Verifica dataframe que no esté vacío 
            if df.empty:
                print(f'Tabla {table_name} (df vacio)')
                continue

            # Carga a la base de datos to_sql crea las tablas no necesita definirlas
            df.to_sql(
                name=table_name,
                con=connection,
                if_exists="replace",
                index=False
            )
            print(f'Tabla Cargada: {table_name}')
            print(f'Tamaño {df.shape}')

            # Crear archivo SQLite
# ↓
# Crear Engine
# ↓
# Preparar diccionario {tabla: dataframe}
# ↓
# Llamar load()
# ↓
# Se crean tablas y se insertan datos
    
