"""Busqueda lineal y binaria con conteo de pasos + comparacion empirica."""
import math
import random

from lista_doble import ListaDoble
from merge_sort import merge_sort


def busqueda_lineal(lista, documento):
    """Busqueda lineal sobre la lista doble. Devuelve (cliente o None, pasos)."""
    nodo, pasos = lista.buscar(documento)
    return (nodo.cliente if nodo else None), pasos


def busqueda_binaria(arreglo, objetivo):
    """Busqueda binaria sobre arreglo ORDENADO de numeros.
    Devuelve (indice o -1, pasos). Cada iteracion del while es 1 paso.
    Recurrencia: T(n) = T(n/2) + O(1)
    """
    bajo, alto = 0, len(arreglo) - 1
    pasos = 0
    while bajo <= alto:
        pasos += 1
        medio = (bajo + alto) // 2
        if arreglo[medio] == objetivo:
            return medio, pasos
        elif arreglo[medio] < objetivo:
            bajo = medio + 1
        else:
            alto = medio - 1
    return -1, pasos


def comparar_empirico(tamanos=(50, 100, 500, 1000, 5000, 10000), pruebas=200):
    """Para cada n mide el promedio de pasos de ambas busquedas.
    Devuelve una lista de filas (n, lineal_prom, binaria_prom, log2n)."""
    random.seed(1)
    filas = []
    for n in tamanos:
        docs = random.sample(range(1, 10 * n), n)
        lista = ListaDoble()
        for d in docs:
            lista.insertar_final({"documento": d})
        ordenado = merge_sort(docs)
        suma_lin = suma_bin = 0
        for _ in range(pruebas):
            objetivo = random.choice(docs)
            suma_lin += busqueda_lineal(lista, objetivo)[1]
            suma_bin += busqueda_binaria(ordenado, objetivo)[1]
        filas.append((n, suma_lin / pruebas, suma_bin / pruebas, math.log2(n)))
    return filas


def imprimir_comparacion(filas):
    print(f"{'n':>8} {'lineal(prom)':>14} {'n/2':>10} {'binaria(prom)':>15} {'log2(n)':>9}")
    for n, lin, bi, lg in filas:
        print(f"{n:>8} {lin:>14.1f} {n/2:>10.1f} {bi:>15.2f} {lg:>9.2f}")


if __name__ == "__main__":
    imprimir_comparacion(comparar_empirico())
