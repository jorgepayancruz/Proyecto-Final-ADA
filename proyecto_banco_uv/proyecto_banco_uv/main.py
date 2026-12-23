"""Banco UV - menu principal.
Ejecutar:  python main.py
"""
import csv
import math
import os
import sqlite3
from datetime import datetime

from busquedas import (busqueda_binaria, busqueda_lineal, comparar_empirico,
                       imprimir_comparacion)
from db.crear_bd import crear_bd
from lista_doble import ListaDoble
from merge_sort import merge_sort

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_BD = os.path.join(CARPETA, "banco.db")
CARPETA_SALIDA = os.path.join(CARPETA, "salida")


# ------------------------------------------------------------------
# Utilidades
# ------------------------------------------------------------------
def conectar():
    con = sqlite3.connect(RUTA_BD)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def confirmar(mensaje):
    """Pide s/n hasta que el usuario responda algo valido."""
    while True:
        r = input(f"{mensaje} (s/n): ").strip().lower()
        if r in ("s", "n"):
            return r == "s"
        print("Responda 's' o 'n'.")


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Debe ingresar un numero entero.")


def leer_decimal(mensaje):
    while True:
        try:
            valor = float(input(mensaje).strip())
            if valor > 0:
                return valor
            print("El monto debe ser mayor que 0.")
        except ValueError:
            print("Debe ingresar un numero.")


def mostrar_cliente(c):
    print(f"\n  Documento: {c['documento']}")
    print(f"  Nombre:    {c['nombre']} {c['apellido']}")
    if not c["cuentas"]:
        print("  (sin cuentas)")
    for cu in c["cuentas"]:
        print(f"  Cuenta {cu['numero']} - {cu['tipo']:<9} saldo: ${cu['saldo']:,.2f}")


# ------------------------------------------------------------------
# Modulo A / B: carga desde la BD
# ------------------------------------------------------------------
def cargar_lista():
    """Carga los clientes (con sus cuentas) desde SQLite a la lista doble."""
    lista = ListaDoble()
    con = conectar()
    clientes = con.execute(
        "SELECT id, documento, nombre, apellido FROM clientes ORDER BY id").fetchall()
    for cid, doc, nom, ape in clientes:
        cuentas = [{"numero": n, "tipo": t, "saldo": s} for n, t, s in con.execute(
            "SELECT numero, tipo, saldo FROM cuentas WHERE cliente_id = ?", (cid,))]
        lista.insertar_final({"id": cid, "documento": doc, "nombre": nom,
                              "apellido": ape, "cuentas": cuentas})
    con.close()
    return lista


def agregar_cliente(lista):
    print("\n--- Agregar cliente ---")
    documento = leer_entero("Documento: ")
    if lista.buscar(documento)[0] is not None:
        print("Ya existe un cliente con ese documento.")
        return
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    if not nombre or not apellido:
        print("Nombre y apellido no pueden estar vacios.")
        return
    tipo = ""
    while tipo not in ("AHORROS", "CORRIENTE"):
        tipo = input("Tipo de cuenta inicial (AHORROS/CORRIENTE): ").strip().upper()
    saldo = leer_decimal("Saldo inicial: ")

    con = conectar()
    cur = con.execute("INSERT INTO clientes (documento, nombre, apellido) VALUES (?,?,?)",
                      (documento, nombre, apellido))
    cid = cur.lastrowid
    maximo = con.execute("SELECT MAX(numero) FROM cuentas").fetchone()[0] or 1000000
    numero = maximo + 1
    con.execute("INSERT INTO cuentas VALUES (?,?,?,?)", (numero, cid, tipo, saldo))
    con.commit()
    con.close()
    lista.insertar_final({"id": cid, "documento": documento, "nombre": nombre,
                          "apellido": apellido,
                          "cuentas": [{"numero": numero, "tipo": tipo, "saldo": saldo}]})
    print(f"Cliente agregado. Cuenta numero {numero}.")


def eliminar_cliente(lista):
    print("\n--- Eliminar cliente ---")
    documento = leer_entero("Documento a eliminar: ")
    cliente, pasos = busqueda_lineal(lista, documento)
    if cliente is None:
        print("No se encontro ese cliente.")
        return
    mostrar_cliente(cliente)
    if not confirmar("Seguro que desea eliminar este cliente y sus cuentas?"):
        print("Operacion cancelada. No se elimino nada.")
        return
    con = conectar()
    con.execute("DELETE FROM clientes WHERE documento = ?", (documento,))
    con.commit()
    con.close()
    lista.eliminar(documento)
    print("Cliente eliminado.")


def consultar_cliente(lista):
    documento = leer_entero("\nDocumento a consultar: ")
    cliente, pasos = busqueda_lineal(lista, documento)
    if cliente is None:
        print(f"No se encontro el cliente (pasos: {pasos}).")
    else:
        mostrar_cliente(cliente)
        print(f"  (encontrado en {pasos} pasos)")


def recorrer(lista, adelante=True):
    datos = lista.recorrer_adelante() if adelante else lista.recorrer_atras()
    print("\nRecorrido", "adelante (cabeza -> cola)" if adelante else "atras (cola -> cabeza)")
    for i, c in enumerate(datos, 1):
        print(f"{i:>3}. {c['documento']:<12} {c['apellido']}, {c['nombre']}")
    print(f"Total: {len(datos)} clientes")


# ------------------------------------------------------------------
# Modulo C: busquedas
# ------------------------------------------------------------------
def busqueda_lineal_menu(lista):
    documento = leer_entero("\nDocumento a buscar (lineal): ")
    cliente, pasos = busqueda_lineal(lista, documento)
    if cliente:
        print(f"Encontrado: {cliente['nombre']} {cliente['apellido']} | pasos = {pasos}")
    else:
        print(f"No encontrado | pasos = {pasos}")


def busqueda_binaria_menu(lista):
    # la binaria necesita el arreglo ordenado: lo ordenamos con nuestro Merge Sort
    documentos = merge_sort([c["documento"] for c in lista.recorrer_adelante()])
    objetivo = leer_entero("\nDocumento a buscar (binaria): ")
    indice, pasos = busqueda_binaria(documentos, objetivo)
    if indice >= 0:
        print(f"Encontrado en la posicion {indice} del arreglo ordenado | pasos = {pasos}")
    else:
        print(f"No encontrado | pasos = {pasos}")
    print(f"(n = {len(documentos)}, log2(n) = {math.log2(len(documentos)):.2f})")


def comparacion_menu():
    print("\nComparacion empirica de pasos (promedio de 200 busquedas por tamano):")
    imprimir_comparacion(comparar_empirico())


# ------------------------------------------------------------------
# Modulo D: Merge Sort + CSV
# ------------------------------------------------------------------
def ordenar_clientes(lista):
    contador = {"comparaciones": 0}
    ordenados = merge_sort(lista.recorrer_adelante(),
                           clave=lambda c: (c["apellido"], c["nombre"]),
                           contador=contador)
    ruta = os.path.join(CARPETA_SALIDA, "clientes_ordenados.csv")
    os.makedirs(CARPETA_SALIDA, exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["apellido", "nombre", "documento", "num_cuentas", "saldo_total"])
        for c in ordenados:
            total = sum(cu["saldo"] for cu in c["cuentas"])
            w.writerow([c["apellido"], c["nombre"], c["documento"],
                        len(c["cuentas"]), f"{total:.2f}"])
    print(f"\nClientes ordenados por apellido y nombre ({contador['comparaciones']} comparaciones).")
    print(f"CSV generado: {ruta}")


def ordenar_cuentas(lista):
    cuentas = []
    for c in lista.recorrer_adelante():
        for cu in c["cuentas"]:
            cuentas.append({**cu, "documento": c["documento"],
                            "titular": f"{c['apellido']} {c['nombre']}"})
    contador = {"comparaciones": 0}
    ordenadas = merge_sort(cuentas, clave=lambda cu: cu["saldo"], contador=contador)
    ruta = os.path.join(CARPETA_SALIDA, "cuentas_por_saldo.csv")
    os.makedirs(CARPETA_SALIDA, exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["numero_cuenta", "tipo", "saldo", "documento", "titular"])
        for cu in ordenadas:
            w.writerow([cu["numero"], cu["tipo"], f"{cu['saldo']:.2f}",
                        cu["documento"], cu["titular"]])
    print(f"\n{len(ordenadas)} cuentas ordenadas por saldo ({contador['comparaciones']} comparaciones).")
    print(f"CSV generado: {ruta}")


# ------------------------------------------------------------------
# Bonificacion: deposito / retiro con historial
# ------------------------------------------------------------------
def mover_dinero(lista, tipo):
    documento = leer_entero("\nDocumento del cliente: ")
    cliente, _ = busqueda_lineal(lista, documento)
    if cliente is None or not cliente["cuentas"]:
        print("Cliente no encontrado o sin cuentas.")
        return
    mostrar_cliente(cliente)
    numero = leer_entero("Numero de cuenta: ")
    cuenta = next((cu for cu in cliente["cuentas"] if cu["numero"] == numero), None)
    if cuenta is None:
        print("Esa cuenta no pertenece al cliente.")
        return
    monto = leer_decimal(f"Monto a {'depositar' if tipo == 'DEPOSITO' else 'retirar'}: ")
    if tipo == "RETIRO" and monto > cuenta["saldo"]:
        print("Fondos insuficientes.")
        return
    cuenta["saldo"] += monto if tipo == "DEPOSITO" else -monto
    con = conectar()
    con.execute("UPDATE cuentas SET saldo = ? WHERE numero = ?", (cuenta["saldo"], numero))
    con.execute("INSERT INTO movimientos (cuenta, tipo, monto, fecha) VALUES (?,?,?,?)",
                (numero, tipo, monto, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    con.commit()
    con.close()
    print(f"Listo. Nuevo saldo: ${cuenta['saldo']:,.2f}")


def ver_historial():
    numero = leer_entero("\nNumero de cuenta: ")
    con = conectar()
    filas = con.execute("SELECT fecha, tipo, monto FROM movimientos WHERE cuenta = ? ORDER BY id",
                        (numero,)).fetchall()
    con.close()
    if not filas:
        print("Sin movimientos.")
    for fecha, tipo, monto in filas:
        print(f"  {fecha}  {tipo:<9} ${monto:,.2f}")


# ------------------------------------------------------------------
# Menu
# ------------------------------------------------------------------
MENU = """
========== BANCO UV ==========
 1. Recorrer lista hacia adelante
 2. Recorrer lista hacia atras
 3. Consultar cliente (datos y saldos)
 4. Agregar cliente
 5. Eliminar cliente (con confirmacion)
 6. Busqueda lineal (cuenta pasos)
 7. Busqueda binaria (cuenta pasos)
 8. Comparar pasos vs n y log2(n)
 9. Ordenar clientes (Merge Sort) -> CSV
10. Ordenar cuentas por saldo (Merge Sort) -> CSV
11. Depositar (bonus)
12. Retirar (bonus)
13. Ver historial de una cuenta (bonus)
14. Regenerar base de datos
 0. Salir
"""


def main():
    if not os.path.exists(RUTA_BD):
        print("No existe banco.db, creandola...")
        crear_bd()
    lista = cargar_lista()
    print(f"Se cargaron {len(lista)} clientes a la lista doble.")

    while True:
        print(MENU)
        op = input("Opcion: ").strip()
        if op == "1":
            recorrer(lista, True)
        elif op == "2":
            recorrer(lista, False)
        elif op == "3":
            consultar_cliente(lista)
        elif op == "4":
            agregar_cliente(lista)
        elif op == "5":
            eliminar_cliente(lista)
        elif op == "6":
            busqueda_lineal_menu(lista)
        elif op == "7":
            busqueda_binaria_menu(lista)
        elif op == "8":
            comparacion_menu()
        elif op == "9":
            ordenar_clientes(lista)
        elif op == "10":
            ordenar_cuentas(lista)
        elif op == "11":
            mover_dinero(lista, "DEPOSITO")
        elif op == "12":
            mover_dinero(lista, "RETIRO")
        elif op == "13":
            ver_historial()
        elif op == "14":
            if confirmar("Esto borra todos los cambios. Continuar?"):
                crear_bd()
                lista = cargar_lista()
                print("Base de datos regenerada.")
        elif op == "0":
            print("Hasta luego.")
            break
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
