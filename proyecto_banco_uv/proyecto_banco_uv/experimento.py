"""Evidencia empirica: pasos medidos vs prediccion teorica.
Ejecutar:  python experimento.py   (necesita matplotlib para la grafica; es opcional)
"""
import math
import os
import random

from busquedas import comparar_empirico
from merge_sort import merge_sort

CARPETA = os.path.dirname(os.path.abspath(__file__))


def medir_merge_sort(tamanos=(100, 500, 1000, 5000, 10000, 50000)):
    random.seed(7)
    filas = []
    for n in tamanos:
        datos = [random.randint(1, 10 * n) for _ in range(n)]
        c = {"comparaciones": 0}
        merge_sort(datos, contador=c)
        filas.append((n, c["comparaciones"], n * math.log2(n)))
    return filas


if __name__ == "__main__":
    busq = comparar_empirico()
    ms = medir_merge_sort()
    print("BUSQUEDAS")
    print(f"{'n':>8} {'lineal':>10} {'n/2':>10} {'binaria':>9} {'log2(n)':>9}")
    for n, a, b, c in busq:
        print(f"{n:>8} {a:>10.1f} {n/2:>10.1f} {b:>9.2f} {c:>9.2f}")
    print("\nMERGE SORT")
    print(f"{'n':>8} {'comparaciones':>14} {'n*log2(n)':>12} {'razon':>7}")
    for n, comp, pred in ms:
        print(f"{n:>8} {comp:>14} {pred:>12.0f} {comp/pred:>7.3f}")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 2, figsize=(10, 4))
        ns = [f[0] for f in busq]
        ax[0].plot(ns, [f[1] for f in busq], "o-", label="Lineal (medido)")
        ax[0].plot(ns, [f[0] / 2 for f in busq], "--", label="n/2 (teorico)")
        ax[0].plot(ns, [f[2] for f in busq], "s-", label="Binaria (medido)")
        ax[0].plot(ns, [f[3] for f in busq], ":", label="log2(n) (teorico)")
        ax[0].set_xscale("log"); ax[0].set_yscale("log")
        ax[0].set_xlabel("n"); ax[0].set_ylabel("pasos"); ax[0].set_title("Busquedas")
        ax[0].legend(); ax[0].grid(alpha=0.3)
        ax[1].plot([f[0] for f in ms], [f[1] for f in ms], "o-", label="Comparaciones (medido)")
        ax[1].plot([f[0] for f in ms], [f[2] for f in ms], "--", label="n log2(n) (teorico)")
        ax[1].set_xscale("log"); ax[1].set_yscale("log")
        ax[1].set_xlabel("n"); ax[1].set_title("Merge Sort")
        ax[1].legend(); ax[1].grid(alpha=0.3)
        plt.tight_layout()
        os.makedirs(os.path.join(CARPETA, "salida"), exist_ok=True)
        plt.savefig(os.path.join(CARPETA, "salida", "evidencia_empirica.png"), dpi=150)
        print("\nGrafica guardada en salida/evidencia_empirica.png")
    except ImportError:
        print("\n(matplotlib no instalado, se omite la grafica)")
