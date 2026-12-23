# Banco UV – Proyecto Final ADA

Banco educativo en Python 3 con SQLite, lista doblemente enlazada, búsqueda lineal/binaria
y Merge Sort propio (con exportación a CSV).

## Requisitos
- Python 3.8 o superior (`sqlite3`, `csv`, `math` vienen incluidos con Python).
- *Opcional:* `matplotlib` solo para generar la gráfica de `experimento.py`
  (`pip install matplotlib`).

## Cómo ejecutar (Windows o Mac)

1. Descomprima/abra la carpeta `proyecto_banco_uv` y entre a ella desde la terminal.
   - Windows (CMD o PowerShell): `cd ruta\a\proyecto_banco_uv`
   - Mac (Terminal): `cd ruta/a/proyecto_banco_uv`
2. *(Opcional)* Crear la base de datos con 60 clientes de prueba:
   - Windows: `python db\crear_bd.py`
   - Mac: `python3 db/crear_bd.py`
   
   Si no se hace, `main.py` la crea automáticamente la primera vez.
3. Ejecutar el menú principal:
   - Windows: `python main.py`
   - Mac: `python3 main.py`

No hay pasos ocultos ni librerías externas obligatorias.

## Menú

| Opción | Qué hace |
|---|---|
| 1 / 2 | Recorre la lista doble hacia adelante / hacia atrás |
| 3 | Consulta un cliente por documento (datos y saldos) |
| 4 | Agrega un cliente con su cuenta inicial (teclado) |
| 5 | Elimina un cliente **solo si el usuario confirma con `s`** |
| 6 | Búsqueda lineal sobre la lista, reporta pasos |
| 7 | Búsqueda binaria sobre arreglo ordenado, reporta pasos |
| 8 | Compara pasos vs n y vs log₂(n) |
| 9 | Ordena clientes (apellido + nombre) con Merge Sort → `salida/clientes_ordenados.csv` |
| 10 | Ordena cuentas por saldo con Merge Sort → `salida/cuentas_por_saldo.csv` |
| 11 / 12 / 13 | Bonus: depositar, retirar, ver historial de movimientos |
| 14 | Regenera la base de datos desde cero |

Para la evidencia empírica del informe: `python experimento.py` (o `python3 experimento.py`).

## Estructura

```
proyecto_banco_uv/
  README.md
  main.py            # menú principal
  lista_doble.py     # nodos y operaciones de la lista doble
  busquedas.py       # búsqueda lineal y binaria + comparación empírica
  merge_sort.py      # Merge Sort propio (sin sorted/list.sort)
  experimento.py     # pasos medidos vs teoría (+ gráfica)
  banco.db           # base SQLite (se puede regenerar)
  db/crear_bd.py     # crea la BD y los datos iniciales
  db/sql/esquema.sql # tablas clientes, cuentas, movimientos
  salida/            # CSV y gráfica generados
  informe.pdf
```

## Referencias
- Cormen, Leiserson, Rivest, Stein. *Introduction to Algorithms* (Teorema Maestro, Merge Sort).
- Documentación oficial del módulo `sqlite3` de Python.
- Apuntes de clase de ADA, Universidad del Valle.
