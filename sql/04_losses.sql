-- Semana 4: frecuencia, severidad y pérdida esperada históricas (burning cost).
-- `deviations` es el DataFrame que devuelve detrend() en notebooks/04_frequency_severity.ipynb.
-- DuckDB lo lee desde el notebook, así que este archivo no corre solo.
-- Semestre malo: rendimiento por debajo del umbral × tendencia (desvío < umbral − 1).
-- Severidad: lo que falta para llegar al umbral, en t/ha. Es lo que pagaría el seguro.

-- Frecuencia, severidad y pérdida esperada por umbral (37 semestres × 3 umbrales = 111 filas)
SELECT t.threshold,
       COUNT(*) AS semesters,
       SUM(CASE WHEN d.deviation < t.threshold - 1 THEN 1 ELSE 0 END) AS bad_semesters,
       AVG(CASE WHEN d.deviation < t.threshold - 1 THEN 1 ELSE 0 END) AS frequency,
       AVG(CASE WHEN d.deviation < t.threshold - 1 THEN t.threshold * d.trend - d.yield_t_ha END) AS severity_t_ha,
       AVG(GREATEST(t.threshold * d.trend - d.yield_t_ha, 0)) AS expected_loss_t_ha
FROM deviations d
CROSS JOIN (VALUES (0.80), (0.85), (0.90)) AS t(threshold)
GROUP BY t.threshold
ORDER BY t.threshold;

-- Percentiles de los desvíos frente a la tendencia
SELECT quantile_cont(deviation, 0.01) AS p01,
       quantile_cont(deviation, 0.05) AS p05,
       quantile_cont(deviation, 0.10) AS p10,
       quantile_cont(deviation, 0.50) AS p50
FROM deviations;
