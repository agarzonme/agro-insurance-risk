# Riesgo y seguro agrícola: el arroz en Colombia

Precio de un seguro agrícola y riesgo de no pagar el crédito para cultivos colombianos, con datos públicos.
Estado: en construcción.

## Motivación

El campo colombiano está expuesto a sequías, inundaciones y a los ciclos de El Niño y La Niña.
Aun así, en 2022 solo cerca del 5% del área sembrada tenía seguro agrícola
([Agronegocios, 2023](https://www.agronegocios.co/agricultura/las-plantaciones-forestales-cana-de-azucar-y-banano-los-cultivos-mas-asegurados-3641557)),
aunque el Estado subsidia hasta el 85% de la prima a los pequeños productores
([El Espectador, 2026](https://www.elespectador.com/economia/finanzas-personales/proteger-al-agro-de-el-nino-estos-son-los-beneficios-del-gobierno-para-los-productores/)).

Este proyecto pregunta: **¿cuánto le cuesta a un arrocero de Casanare no tener seguro?**
Estima la probabilidad de que una mala cosecha deje al productor sin cómo pagar su crédito,
la prima de un seguro que cubra ese riesgo y cuánto baja esa probabilidad cuando el
productor está asegurado.

La productividad agrícola ha sido históricamente una base del desarrollo económico
(Johnston y Mellor, 1961). Vengo de una familia del campo, y el código está pensado para
extender este análisis a otros cultivos.

## Datos

**Rendimientos:** DANE–Fedearroz, [Encuesta Nacional de Arroz Mecanizado (ENAM)](https://www.dane.gov.co/index.php/estadisticas-por-tema/agropecuario/encuesta-de-arroz-mecanizado),
hoja "Históricos", por departamento.

- **Semestral, no anual:** el seguro y el crédito van atados a cada cosecha, y un promedio
  anual puede esconder los semestres malos.
- **Desde 2008-I:** en la serie publicada, los rendimientos del semestre II de 2000 a 2007
  son iguales a los del semestre I del año siguiente en todos los departamentos, así que
  esos años se excluyen (quedan 37 semestres para Casanare).

**Costo de producción:** $6.719.257 por hectárea, arroz secano, zona Llanos, 2025-I
([Fedearroz, costos de producción](https://fedearroz.com.co/es/fondo-nacional-del-arroz/investigaciones-economicas/estadisticas-arroceras/costos/)).
Fedearroz solo publica el costo para la zona Llanos; se usa como aproximación para
Casanare, que concentra la mayor parte del área arrocera de los Llanos.

| Rubro | $ por hectárea |
| --- | ---: |
| Fertilización | 1.733.026 |
| Preparación del suelo y siembra | 1.420.785 |
| Protección del cultivo | 1.256.792 |
| Cosecha y transporte | 1.038.481 |
| Otros | 664.580 |
| Arriendo de la tierra | 558.596 |
| Asistencia técnica | 46.996 |
| Riego | 0 |
| **Total** | **6.719.257** |

**Precio:** $1.352.000 por tonelada de arroz paddy verde, promedio del mercado de Yopal, 2025-I
([Fedearroz, precios del sector arrocero](https://www.fedearroz.com.co/es/fondo-nacional-del-arroz/investigaciones-economicas/estadisticas-arroceras/precios-del-sector-arrocero/)).

**Clima:**

- **Índice ONI (El Niño y La Niña):** NOAA,
  [Oceanic Niño Index](https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt), mensual
  desde 1950. Es el promedio de 3 meses de la anomalía de temperatura del mar en el Pacífico
  tropical; cada ventana se asigna a su mes central. Desde +0,5 hay El Niño y desde −0,5, La Niña.
- **Lluvia diaria:** IDEAM, [DHIME](http://dhime.ideam.gov.co/atencionciudadano/), parámetro
  "Día pluviométrico (convencional)", de enero de 2007 a marzo de 2026. Se escogieron
  estaciones en los municipios de Casanare con más área sembrada en arroz, según el promedio
  del primer semestre de 2013 a 2026 del
  [anexo por municipios de la ENAM](https://www.dane.gov.co/files/operaciones/ENAM/area_sembrada_llanos_Isem26.xlsx).
  Los tres municipios con estación útil suman cerca del 44% del área sembrada de Casanare.
  Maní, el tercero (14%), no tiene datos de lluvia en el DHIME.

| Estación IDEAM (código) | Área sembrada del municipio | Cobertura |
| --- | --- | --- |
| Paz de Ariporo (36015010) | 1.º en Casanare (18%) | Diaria completa de 2007 a 2023; faltan abril y mayo de 2020 y buena parte de 2024 a 2026. Es la estación principal. |
| San Luis de Palenque (35230010) | 2.º (15%) | Diaria completa desde 2018. Antes registra unos 165 días por año, con totales anuales parecidos a los de los años completos: los días sin dato eran, sobre todo, días secos sin anotar. |
| Trinidad (35235040) | 4.º (11%) | Registra sobre todo los días con lluvia y tiene huecos reales, como mayo de 2011. |
| Nunchía (35210030) | 5.º (9%) | Solo tiene datos de 2019 y 2020 (220 días), así que se descarta. |

**Cada cosecha con su clima:** en la ENAM, el periodo es el semestre en que se cosecha, y lo
cosechado se sembró el semestre anterior. En Casanare casi todo se siembra en el primer
semestre, en secano, y se cosecha entre agosto y octubre: en 2024, el periodo II reunió cerca
del 92% de la producción del año. Por eso cada cosecha se une con el clima de los meses en que
estuvo en el campo: de abril a septiembre para el periodo II y de octubre a marzo para el
periodo I.

### Limitaciones

- **Promedios por departamento:** la ENAM no tiene datos por finca. Las pérdidas de unas
  fincas se compensan con las de otras, así que una finca sola tiene más riesgo del que
  muestran estos datos.
- **Serie corta:** 37 semestres, de 2008-I a 2026-I. Los datos anteriores se excluyeron
  porque no son confiables (ver arriba).
- **Pocos semestres malos:** frente a su tendencia, ningún semestre cae por debajo del 80%,
  uno cae por debajo del 85% (2011-II) y tres por debajo del 90%. Con tan pocos casos, la
  historia sola no alcanza para estimar la probabilidad de pérdida, y por eso se complementa
  con un modelo de simulación.
- **Las pérdidas vienen en racha:** los tres peores semestres (2011-II, 2012-I y 2013-II)
  son seguidos, así que no se puede suponer, sin revisarlo, que cada semestre es
  independiente del anterior.
- **Lluvia con huecos y datos recientes sin validar:** un día sin dato puede ser un día seco
  que no se anotó o un día que nadie midió. Además, desde 2018 los datos del IDEAM de estas
  estaciones figuran como preliminares o en revisión.

## Metodología

El análisis tiene cuatro pasos. Las funciones están en `src/risk.py` y sirven para cualquier
cultivo y región.

1. **Tendencia y desvío.** El rendimiento cambia con la tecnología, así que cada semestre se
   compara con su tendencia y no con el promedio. Se ajusta una tendencia lineal por separado a
   los semestres I y II (`detrend()`) y se mide el desvío: rendimiento / tendencia − 1.
2. **Siniestro y umbral.** Un semestre es malo cuando rinde menos que un porcentaje de su
   tendencia: 80%, 85% o 90%. El umbral funciona como un deducible: con 85%, el productor asume
   el primer 15% de la caída y el seguro paga solo lo que queda por debajo.
3. **Frecuencia, severidad y pérdida esperada.** La frecuencia es la proporción de semestres
   malos (`loss_frequency()`). La severidad es lo que falta en promedio para llegar al umbral
   cuando hay siniestro, en toneladas por hectárea (`loss_severity()`). La pérdida esperada por
   semestre es frecuencia × severidad. Calculada con los semestres observados se llama
   *burning cost*.
4. **Distribución y simulación de Monte Carlo.** Con solo 1 a 3 semestres malos, la historia
   no alcanza para estimar el riesgo. Por eso se ajustan dos distribuciones a los desvíos: una
   normal y una skew-normal, que permite que las caídas sean más fuertes que las subidas. Se
   revisan con gráficos Q-Q y con cada una se simulan 100.000 semestres
   (`simulate_deviations()`, semilla 42). Los desvíos simulados se pasan a toneladas con la
   tendencia de 2025-II (5,29 t/ha), el último semestre II, que es la cosecha principal. Cada
   semestre simulado es independiente de los demás: eso sirve para el precio de un semestre,
   pero no para la probabilidad de dos semestres malos seguidos, porque las pérdidas observadas
   vienen en racha.

## Hallazgos exploratorios

Se cruzó el desvío de cada cosecha frente a su tendencia con el ONI promedio y la lluvia de los
meses en que estuvo en el campo. La lluvia es la de Paz de Ariporo; cuando a su ventana le falta
más de una semana de datos, se usa la de San Luis de Palenque, y si las dos están incompletas, el
dato queda vacío (solo pasa en 2026-I).

1. **El clima promedio de la temporada casi no explica el rendimiento.** La correlación del
   desvío con el ONI y con la lluvia va de −0,24 a 0,11. En la cosecha II, la principal, es
   prácticamente cero: −0,03 con el ONI y 0,01 con la lluvia.
2. **Cada semestre malo tuvo un clima distinto.** 2011-II fue la cosecha II más lluviosa de la
   serie (1.976 mm) y tuvo La Niña; 2013-II fue de las más secas (1.232 mm), con el ONI neutro
   (−0,33). Un total de lluvia por temporada no distingue el exceso de agua de la falta de agua.
3. **La Niña sube la probabilidad de un semestre malo, pero con muy pocos casos.** Con el umbral
   de 90%, un semestre malo pasó en 2 de las 12 cosechas con La Niña (16,7%) y en 1 de las 25
   sin La Niña (4,0%). Con solo 3 semestres malos no se puede concluir. Un seguro que pagara
   según el ONI habría tenido riesgo base: habría pagado en 10 cosechas con La Niña que no
   tuvieron pérdida, y no habría pagado en 2013-II.

## Referencias

- Johnston, B. F., y Mellor, J. W. (1961). The Role of Agriculture in Economic Development.
  *The American Economic Review*, 51(4), 566–593.
