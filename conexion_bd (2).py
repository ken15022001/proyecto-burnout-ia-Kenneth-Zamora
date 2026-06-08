
import sqlite3
import pandas as pd

def integrar_datos_a_sql(
    archivo_csv="DEPENDENCIA DE LA IA.csv",
    nombre_bd="proyecto_psicologia_ia.db",
    nombre_tabla="analisis_usuarios"
):
    """
    Lee un archivo CSV, crea una base de datos SQLite
    e inserta los registros en una tabla.
    """

    conexion = None

    try:
        # 1. Leer el archivo CSV
        print("Leyendo archivo CSV...")

        df = pd.read_csv(archivo_csv, sep=';')

        print(f"OK: Archivo cargado correctamente.")
        print(f"Registros: {len(df)}")
        print(f"Columnas: {len(df.columns)}")

        # 2. Conectar a SQLite
        conexion = sqlite3.connect(nombre_bd)

        print(f"OK: Conexión establecida con '{nombre_bd}'")

        # 3. Insertar datos en la tabla
        df.to_sql(
            name=nombre_tabla,
            con=conexion,
            if_exists='replace',
            index=False
        )

        print(f"OK: Tabla '{nombre_tabla}' creada/actualizada.")

        # 4. Verificar inserción
        consulta = pd.read_sql_query(
            f"SELECT COUNT(*) AS total_registros FROM {nombre_tabla}",
            conexion
        )

        total = consulta.loc[0, "total_registros"]

        print(f"OK: Registros almacenados en la BD: {total}")

        # 5. Mostrar muestra de datos
        muestra = pd.read_sql_query(
            f"SELECT * FROM {nombre_tabla} LIMIT 5",
            conexion
        )

        print("\nPrimeros registros almacenados:")
        print(muestra)

        print("\nProceso completado exitosamente.")

    except FileNotFoundError:
        print(f"ERROR: No se encontró el archivo '{archivo_csv}'")

    except pd.errors.ParserError:
        print("ERROR: Problema al interpretar el archivo CSV.")
        print("Verifique el separador utilizado.")

    except Exception as e:
        print(f"ERROR: {e}")

    finally:
        if conexion:
            conexion.close()
            print("\nConexión cerrada correctamente.")

if __name__ == "__main__":
    integrar_datos_a_sql()
