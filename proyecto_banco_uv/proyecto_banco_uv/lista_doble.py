"""Lista doblemente enlazada de clientes."""


class Nodo:
    def __init__(self, cliente):
        self.cliente = cliente  # diccionario con los datos del cliente
        self.anterior = None
        self.siguiente = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    # ---------- insertar ----------
    def insertar_final(self, cliente):
        """O(1): tenemos referencia a la cola."""
        nuevo = Nodo(cliente)
        if self.cabeza is None:
            self.cabeza = self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamano += 1

    # ---------- recorridos ----------
    def recorrer_adelante(self):
        """Cabeza -> cola. Devuelve la lista de clientes en ese orden."""
        resultado = []
        actual = self.cabeza
        while actual is not None:
            resultado.append(actual.cliente)
            actual = actual.siguiente
        return resultado

    def recorrer_atras(self):
        """Cola -> cabeza."""
        resultado = []
        actual = self.cola
        while actual is not None:
            resultado.append(actual.cliente)
            actual = actual.anterior
        return resultado

    # ---------- buscar ----------
    def buscar(self, documento):
        """Busqueda lineal por documento.
        Devuelve (nodo o None, pasos). Cada nodo visitado cuenta como 1 paso."""
        pasos = 0
        actual = self.cabeza
        while actual is not None:
            pasos += 1
            if actual.cliente["documento"] == documento:
                return actual, pasos
            actual = actual.siguiente
        return None, pasos

    # ---------- eliminar ----------
    def eliminar(self, documento):
        """Elimina el nodo con ese documento. Devuelve True si lo encontro."""
        nodo, _ = self.buscar(documento)
        if nodo is None:
            return False
        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.cabeza = nodo.siguiente
        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.cola = nodo.anterior
        self.tamano -= 1
        return True

    def __len__(self):
        return self.tamano
