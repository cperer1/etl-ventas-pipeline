CREATE TABLE IF NOT EXISTS ventas(
    fecha DATE,
    cliente VARCHAR(100),
    pais VARCHAR(50),
    zona VARCHAR(50),
    producto VARCHAR(100),
    cantidad INT,
    precio_unitario NUMERIC,
    ingresos NUMERIC,
    costos NUMERIC,
    margen NUMERIC
);

-- Cargar datos desde staging

INSERT INTO ventas (
    fecha,
    cliente,
    pais,
    continente ,
    producto,
    cantidad,
    precio_unitario,
    ingresos,
    costos,
    margen
)
SELECT 
    fecha_pedido,
    id_cliente,
    pais,
    zona,
    tipo_de_producto,
    unidades,
    precio_unitario,
    ingresos,
    importe_coste_total,
    margen
FROM ventas_staging;