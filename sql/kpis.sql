-- Ingresos totales
SELECT SUM(ingresos) AS ingresos_totales
FROM ventas;

-- Margen total y promedio
SELECT 
  SUM(margen) AS margen_total,
  AVG(margen) AS margen_promedio
FROM ventas;

-- Top 5 productos por ingresos
SELECT
 producto,
SUM(ingresos) AS total_ingresos
FROM ventas
GROUP BY ciudad
ORDER BY total_ingresos DESC
LIMIT 5;

--Ventas por ciudad
SELECT 
 pais,
 SUM(ingresos) AS ingresos_pais
FROM ventas
GROUP BY pais
ORDER BY ingresos_pais;

SELECT ciudad FROM ventas;


