"""Merge Sort propio (Divide y venceras). No usa sorted() ni list.sort()."""


def merge_sort(datos, clave=lambda x: x, contador=None):
    """Devuelve una lista nueva ordenada de menor a mayor segun 'clave'.
    contador: diccionario opcional {'comparaciones': 0} para medir pasos.
    Recurrencia: T(n) = 2T(n/2) + O(n)
    """
    if len(datos) <= 1:
        return list(datos)
    medio = len(datos) // 2
    izquierda = merge_sort(datos[:medio], clave, contador)   # T(n/2)
    derecha = merge_sort(datos[medio:], clave, contador)     # T(n/2)
    return _mezclar(izquierda, derecha, clave, contador)     # O(n)


def _mezclar(izq, der, clave, contador):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if contador is not None:
            contador["comparaciones"] += 1
        if clave(izq[i]) <= clave(der[j]):
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    # lo que sobre ya esta ordenado
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado
