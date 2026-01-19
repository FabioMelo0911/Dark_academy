from conectar_logger import connect_to_mysql
from config import config

# Nombre de la base de datos (personalizada)
DB_NAME = "Dark_Academy_Fabio"


def crear_base_datos():
    conn = connect_to_mysql(config)
    cursor = conn.cursor()

    # Crear base de datos si no existe
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    cursor.execute(f"USE {DB_NAME}")

    # Tabla alumnos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alumnos (
        expediente VARCHAR(10) PRIMARY KEY,
        nombre VARCHAR(50) NOT NULL,
        apellidos VARCHAR(50) NOT NULL
    )
    """)

    # Tabla modulos
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS modulos (
        codigo VARCHAR(10) PRIMARY KEY,
        nombre VARCHAR(100) NOT NULL
    )
    """)

    # Tabla notas (clave primaria compuesta)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notas (
        expediente VARCHAR(10),
        codigo VARCHAR(10),
        nota INT,
        PRIMARY KEY (expediente, codigo),
        FOREIGN KEY (expediente) REFERENCES alumnos(expediente)
            ON DELETE CASCADE
            ON UPDATE CASCADE,
        FOREIGN KEY (codigo) REFERENCES modulos(codigo)
            ON DELETE CASCADE
            ON UPDATE CASCADE
    )
    """)

    # Tabla usuarios (seguridad)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INT AUTO_INCREMENT PRIMARY KEY,
        usuario VARCHAR(30) NOT NULL UNIQUE,
        password VARCHAR(1024) NOT NULL
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()

    print("✅ Base de datos y tablas creadas correctamente.")


if __name__ == "__main__":
    crear_base_datos()
