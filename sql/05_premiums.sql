-- Semana 5: prima comercial y prima neta con subsidio, por umbral, modelo y tipo de productor.
-- `premiums` es el DataFrame con la prima pura de notebooks/05_premium.ipynb (threshold, model, pure_cop_ha).
-- DuckDB lo lee desde el notebook, así que este archivo no corre solo.
-- Las rutas de los CSV son relativas a la carpeta notebooks/, desde donde corre el notebook.
-- La base se abre con read_only=True, por eso las vistas son TEMP: duran mientras el kernel esté abierto.
-- Prima comercial = prima pura × (1 + recargo) / (1 − gastos).
-- Subsidio (ISA, segundo semestre de 2026) = % del subsidio × mín(prima comercial, 10% del valor asegurado).

-- Parámetros del arroz: precio, valor asegurado (costo por hectárea), recargo y gastos
CREATE OR REPLACE TEMP VIEW rice_params AS
SELECT price_cop_per_t, cost_cop_per_ha, loading, expenses
FROM read_csv('../config/crops.csv')
WHERE crop = 'arroz';

-- Prima comercial por umbral y modelo (9 filas: 3 umbrales × 3 modelos)
CREATE OR REPLACE TEMP VIEW commercial AS
SELECT p.threshold,
       p.model,
       p.pure_cop_ha,
       p.pure_cop_ha * (1 + r.loading) / (1 - r.expenses) AS commercial_cop_ha,
       r.cost_cop_per_ha
FROM premiums p
CROSS JOIN rice_params r;

-- Prima neta por tipo de productor (18 filas: 9 primas × 2 tipos de productor)
CREATE OR REPLACE TEMP VIEW net_premiums AS
SELECT c.threshold,
       c.model,
       s.producer_type,
       c.commercial_cop_ha,
       s.subsidy_rate * LEAST(c.commercial_cop_ha, s.premium_cap * c.cost_cop_per_ha) AS subsidy_cop_ha,
       c.commercial_cop_ha
         - s.subsidy_rate * LEAST(c.commercial_cop_ha, s.premium_cap * c.cost_cop_per_ha) AS net_cop_ha
FROM commercial c
CROSS JOIN read_csv('../config/subsidy.csv') s;

-- Prima neta con la skew-normal, el modelo que mejor ajusta a los desvíos
SELECT threshold, producer_type, ROUND(net_cop_ha) AS net_cop_ha
FROM net_premiums
WHERE model = 'skew-normal'
ORDER BY threshold, producer_type;
