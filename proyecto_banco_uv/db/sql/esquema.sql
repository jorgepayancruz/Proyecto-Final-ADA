-- Esquema del Banco UV
DROP TABLE IF EXISTS movimientos;
DROP TABLE IF EXISTS cuentas;
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    documento INTEGER NOT NULL UNIQUE,
    nombre    TEXT NOT NULL,
    apellido  TEXT NOT NULL
);

CREATE TABLE cuentas (
    numero     INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL,
    tipo       TEXT NOT NULL CHECK (tipo IN ('AHORROS', 'CORRIENTE')),
    saldo      REAL NOT NULL DEFAULT 0,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
);

-- Bonificacion: historial simple de movimientos
CREATE TABLE movimientos (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    cuenta  INTEGER NOT NULL,
    tipo    TEXT NOT NULL CHECK (tipo IN ('DEPOSITO', 'RETIRO')),
    monto   REAL NOT NULL,
    fecha   TEXT NOT NULL,
    FOREIGN KEY (cuenta) REFERENCES cuentas(numero) ON DELETE CASCADE
);
