"""Crea banco.db con el esquema y 60 clientes de prueba.
Uso:  python db/crear_bd.py
"""
import os
import random
import sqlite3

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_BD = os.path.join(CARPETA, "..", "banco.db")
RUTA_SQL = os.path.join(CARPETA, "sql", "esquema.sql")

NOMBRES = ["Juan", "Maria", "Carlos", "Laura", "Andres", "Camila", "Santiago",
           "Valentina", "Daniel", "Sofia", "Felipe", "Daniela", "Sebastian",
           "Natalia", "Mateo", "Paula", "Jose", "Luisa", "David", "Mariana"]
APELLIDOS = ["Garcia", "Rodriguez", "Martinez", "Lopez", "Gonzalez", "Perez",
             "Sanchez", "Ramirez", "Torres", "Diaz", "Vargas", "Castro",
             "Rojas", "Moreno", "Ortiz", "Gomez", "Herrera", "Medina",
             "Cardona", "Mejia"]


def crear_bd(cantidad=60, ruta=RUTA_BD):
    random.seed(42)  # para que siempre salgan los mismos datos
    if os.path.exists(ruta):
        os.remove(ruta)
    con = sqlite3.connect(ruta)
    with open(RUTA_SQL, encoding="utf-8") as f:
        con.executescript(f.read())

    documentos = random.sample(range(10_000_000, 1_200_000_000), cantidad)
    numero_cuenta = 1000001
    for doc in documentos:
        cur = con.execute(
            "INSERT INTO clientes (documento, nombre, apellido) VALUES (?,?,?)",
            (doc, random.choice(NOMBRES), random.choice(APELLIDOS)))
        cid = cur.lastrowid
        # cada cliente tiene 1 o 2 cuentas
        for tipo in random.sample(["AHORROS", "CORRIENTE"], random.randint(1, 2)):
            saldo = round(random.uniform(0, 20_000_000), 2)
            con.execute("INSERT INTO cuentas VALUES (?,?,?,?)",
                        (numero_cuenta, cid, tipo, saldo))
            numero_cuenta += 1
    con.commit()
    con.close()
    return cantidad


if __name__ == "__main__":
    n = crear_bd()
    print(f"Base de datos creada en {os.path.abspath(RUTA_BD)} con {n} clientes.")
