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

Los rubros suman 6.719.256 por el redondeo de la fuente.

**Precio:** $1.352.000 por tonelada de arroz paddy verde, promedio del mercado de Yopal, 2025-I
([Fedearroz, precios del sector arrocero](https://www.fedearroz.com.co/es/fondo-nacional-del-arroz/investigaciones-economicas/estadisticas-arroceras/precios-del-sector-arrocero/)).

**Subsidio al seguro (ISA, segundo semestre de 2026):** hasta el 85% de la prima para pequeños
productores y hasta el 35% para medianos ([El Espectador, 2026](https://www.elespectador.com/economia/finanzas-personales/proteger-al-agro-de-el-nino-estos-son-los-beneficios-del-gobierno-para-los-productores/)).
Se calcula sobre el menor valor entre la prima comercial y el 10% del valor asegurado
([Finagro, Circular Externa 77 de 2026](https://www.finagro.com.co/sites/default/files/notifications/2026-07/Circular%20Externa%20No.%2077%20de%202026.pdf)).
Está en `config/subsidy.csv`.

**Mercado de seguros de arroz:** hectáreas aseguradas, valor asegurado, subsidio, prima promedio
y siniestralidad del seguro de arroz en Colombia, año por año, de 2010 a 2019
([Finagro, ficha de inteligencia del cultivo de arroz](https://www.finagro.com.co/sites/default/files/ficha_de_inteligencia_-_arroz.pdf), tabla 3,
noviembre de 2020). Está en `data/raw/finagro_rice_insurance_2010_2019.csv`.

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

- **Promedios por departamento:** la serie histórica publicada de la ENAM es por departamento,
  no por finca. Las pérdidas de unas fincas se compensan con las de otras, así que una finca
  sola tiene más riesgo del que muestran estos datos (ver Resultados).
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
- **Precio y costo fijos:** el modelo usa el precio de 2025-I y el costo de producción de 2025-I
  en todos los semestres. El seguro que se modela es de rendimiento: no cubre la caída del precio
  (ver Resultados).
- **Recargo y gastos supuestos:** el recargo de 20% y los gastos de 25% no salen de una
  aseguradora. Con valores entre 10% y 50% de recargo y entre 15% y 35% de gastos, la prima
  cambia mucho menos que al cambiar de modelo.
- **Crédito de ejemplo:** el crédito por el 80% del costo de producción, al 17% anual y con un
  solo pago a la cosecha, es un supuesto. No son las condiciones de un crédito real de Finagro o
  de un banco.
- **Escenario de finca supuesto:** no hay datos públicos de rendimiento por finca. El riesgo de la
  finca se calibra con la tasa que cobró el mercado, y como las aseguradoras pagaron en siniestros
  más del doble de lo que cobraron, el riesgo real de una finca puede ser mayor que el del
  escenario.
- **Cifras con mucha incertidumbre:** con 37 semestres, una probabilidad pequeña, como el 0,95%
  del departamento, se estima con mucho margen de error, y los datos no alcanzan para descartar
  la normal frente a la skew-normal, aunque la prima cambia 4,7 veces entre una y otra. Las
  cifras sirven para comparar escenarios, no como valores exactos.

## Metodología

El análisis tiene siete pasos. Las funciones están en `src/risk.py` y sirven para cualquier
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
5. **Precio del seguro.** El pago de un semestre es lo que falta para llegar al umbral,
   multiplicado por el precio, con tope en el valor asegurado, que es el costo de producción
   (`payout()`). La prima pura es el promedio del pago (`pure_premium()`). La prima comercial
   le suma un recargo por incertidumbre de 20% y gastos de 25% de la prima cobrada:
   prima pura × 1,2 / 0,75 (`commercial_premium()`). Los gastos dividen porque son una parte
   de lo que se cobra, no de la prima pura. La prima neta es lo que paga el productor después
   del subsidio (`net_premium()`). La tasa es la prima sobre el valor asegurado. El detalle está
   en `notebooks/05_premium.ipynb` y `sql/05_premiums.sql`.
6. **Crédito y probabilidad de no pagar.** Se supone un crédito por el 80% del costo de
   producción, al 17% anual, que se paga en un solo pago a la cosecha, seis meses después. La
   cuota es crédito × (1 + 0,17 / 2) = 5.832.315 pesos por hectárea, y para pagarla hacen falta
   4,31 t/ha, 18,5% menos que la tendencia. El ingreso del semestre es la cosecha por el precio,
   más el pago del seguro, menos la prima neta (`harvest_income()`). La probabilidad de no pagar
   es la proporción de semestres simulados en que el ingreso no alcanza para la cuota
   (`default_probability()`). Lo que queda sin pagar es el promedio de lo que falta, contando
   como cero los semestres en que sí alcanza (`expected_unpaid()`): es la pérdida esperada del
   crédito antes de que el banco recupere algo.
7. **Escenario de finca.** Como no hay datos por finca, los desvíos simulados del departamento
   se multiplican por un factor k, sin dejar que una caída pase del 100%. El factor se escoge para
   que la prima pura con 85% sea la que implica la tasa del mercado: 8,8% × 0,75 / 1,2 = 5,5% del
   valor asegurado. Sale k = 4,06, y la desviación estándar de los desvíos pasa de 6,4% a 25,9%.
   El detalle está en `notebooks/06_default_probability.ipynb`.

## Resultados

**Con los promedios del departamento, el arrocero de Casanare parece casi no tener riesgo, pero
el mercado real de seguros de arroz dice lo contrario.** Con el umbral de 85%, el seguro
costaría el 0,144% del valor asegurado: unos 9.700 pesos por hectárea al semestre. Entre 2010 y
2019, las aseguradoras cobraron por el seguro de arroz el 8,8% del valor asegurado y aun así
pagaron en siniestros más del doble de lo que cobraron.

**Para una finca, el seguro sí cambia el resultado.** En el escenario de finca, sin seguro, el
crédito no se paga en cerca de 1 de cada 5 semestres. Con el subsidio y el precio de 2025-I, un
seguro de 85% elimina ese riesgo para el pequeño productor, y uno de 90% para el mediano. Con el
precio de 2026, el pequeño necesita 90% y el mediano no queda protegido: el seguro protege la
cosecha, no el precio.

### El precio del seguro

Pesos por hectárea y por semestre, con la skew-normal y un valor asegurado de 6.719.257 pesos
por hectárea:

| Umbral | Prima pura | Prima comercial | Tasa comercial | Prima neta, pequeño productor | Prima neta, mediano productor |
| --- | ---: | ---: | ---: | ---: | ---: |
| 80% | 1.311 | 2.097 | 0,031% | 315 | 1.363 |
| 85% | 6.046 | 9.674 | 0,144% | 1.451 | 6.288 |
| 90% | 22.711 | 36.338 | 0,541% | 5.451 | 23.619 |

1. **El modelo pesa más que los supuestos.** Con la normal, la prima comercial con 85% baja a
   2.062 pesos, 4,7 veces menos. En cambio, el recargo y los gastos, dentro de rangos
   razonables, la mueven solo entre 7.825 y 13.953 pesos.
2. **El tope del subsidio no se alcanza.** Ninguna prima se acerca al 10% del valor asegurado,
   así que el pequeño productor paga el 15% de la prima comercial y el mediano el 65%. Con 85%,
   el pequeño pagaría unos 1.450 pesos por hectárea al semestre, poco más de lo que vale un kilo
   de arroz paddy.
3. **El seguro no cubre todo el costo de producción.** Con 85%, aun con pérdida total, el seguro
   paga como máximo unos 6.080.000 pesos por hectárea: el 85% de la cosecha esperada, menos de lo
   que cuesta producirla.

### Comparación con el mercado

| | Modelo (Casanare, umbral de 85%) | Mercado (arroz en Colombia, 2010–2019) | Veces |
| --- | ---: | ---: | ---: |
| Tasa cobrada | 0,144% | 8,8% | 61 |
| Siniestros pagados sobre el valor asegurado | 0,090% | 19,8% | 220 |

Fuente del mercado: [Finagro, ficha de inteligencia del cultivo de arroz](https://www.finagro.com.co/sites/default/files/ficha_de_inteligencia_-_arroz.pdf),
tabla 3. La tasa y los siniestros son promedios ponderados por el valor asegurado de cada año.

1. **El promedio del departamento esconde el riesgo de cada finca.** El rendimiento de Casanare
   promedia miles de fincas: cuando una se inunda o le cae una plaga, otras rinden bien y el
   promedio casi no se mueve. El seguro, en cambio, le paga a cada finca por separado. El modelo
   sirve para medir el riesgo del departamento, pero se queda corto para ponerle precio a un
   seguro por finca.
2. **La diferencia entre los datos no explica la brecha.** Los datos del mercado son de todo el
   país y de 2010 a 2019, y los del modelo son de Casanare. El riesgo de Casanare puede estar por
   encima o por debajo del promedio nacional, pero esa diferencia no alcanza para explicar una
   brecha de 61 veces.
3. **El seguro sí le sirvió al productor.** Por cada peso de prima, las aseguradoras pagaron 2,26
   en siniestros. Como el Estado subsidió el 65% de las primas, por cada peso que puso el
   productor recibió en promedio 6,5. Es un promedio de todo el periodo: no le pasó igual a cada
   productor.

### La probabilidad de no pagar el crédito

Por semestre, con la skew-normal y el precio de 2025-I. La prima neta y lo que queda sin pagar
están en pesos por hectárea:

| Seguro | Prima neta de la finca | No paga, departamento | No paga, finca | Queda sin pagar, finca |
| --- | ---: | ---: | ---: | ---: |
| Sin seguro | 0 | 0,95% | 21,7% | 311.713 |
| 80%, pequeño productor | 69.241 | 0,96% | 22,6% | 38.576 |
| 80%, mediano productor | 300.046 | 0,96% | 25,7% | 94.334 |
| 85%, pequeño productor | 88.694 | 0% | 0% | 0 |
| 85%, mediano productor | 384.342 | 0% | 26,9% | 35.468 |
| 90%, pequeño productor | 177.976 | 0% | 0% | 0 |
| 90%, mediano productor | 513.939 | 0% | 0% | 0 |

![Probabilidad de no pagar el crédito y lo que queda sin pagar en el escenario de finca](figures/default_probability_farm.png)

1. **Con los datos del departamento, un seguro de 85% o 90% elimina el riesgo de no pagar; uno de
   80% no sirve.** Con 80%, lo mínimo que deja el seguro (unos 5.722.000 pesos por hectárea) no
   alcanza para la cuota (5.832.315): el umbral tiene que quedar por encima del punto en que el
   crédito deja de pagarse.
2. **En el escenario de finca, el crédito no se paga en 1 de cada 5 semestres.** Para que el
   modelo cobre lo que cobra el mercado, el rendimiento de la finca tiene que variar unas 4 veces
   más que el promedio de Casanare. Sin seguro, queda sin pagar, en promedio, 312.000 pesos por
   hectárea.
3. **Con seguro de 85%, el pequeño productor siempre paga; el mediano no.** El pequeño paga el 15%
   de la prima y en el peor semestre le quedan 5.991.295 pesos por hectárea, más que la cuota. El
   mediano paga el 65%, le quedan 5.695.648 y no paga en el 26,9% de los semestres, más a menudo
   que sin seguro, porque la prima le resta en todos los semestres. Pero le falta poco: lo que
   queda sin pagar baja de 312.000 a 35.000 pesos por hectárea (89% menos). El seguro protege el
   crédito solo si lo mínimo que deja alcanza para la cuota, y el subsidio es lo que hace que
   alcance.
4. **Con seguro de 90%, los dos quedan protegidos.** Aquí el tope del subsidio se usa por primera
   vez: la prima comercial (749.113 pesos por hectárea) pasa del 10% del valor
   asegurado (671.926), y el subsidio se calcula solo sobre ese 10%.

### El riesgo que el seguro no cubre: el precio

**El seguro agrícola que se vende hoy protege la cosecha del clima, pero no del precio. En 2026,
las inundaciones afectaron cerca del 7% del arroz sembrado en Casanare; la caída del precio, toda
la cosecha.**

1. **Lo que cubren las pólizas.** Desde 2021, la ley permite que el seguro agropecuario cubra
   riesgos de mercado ([Ley 2178 de 2021](https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=177547)),
   pero las pólizas que se ofrecen cubren eventos climáticos y biológicos: exceso o déficit de
   lluvia, inundaciones, vientos, plagas y enfermedades
   ([Finagro, en Agronegocios](https://www.agronegocios.co/clima/seguro-agropecuario-es-util-para-enfrentar-la-temporada-invernal-2622656);
   [Bancolombia, Plan Agro Protegido](https://www.bancolombia.com/negocios/productos/seguros/plan-agro-protegido)).
   En octubre de 2026, el Gobierno anunció que priorizará mecanismos de cobertura de precios y
   que estructurará un fondo de estabilización de precios para el arroz
   ([La República](https://www.larepublica.co/economia/gobierno-anuncio-plan-para-ordenar-siembras-y-proteger-a-los-productores-de-arroz-4506053)):
   esa protección todavía no existe.
2. **Lo que pasó en 2026.** Las inundaciones de julio afectaron más de 13.000 hectáreas de arroz
   en Casanare, cerca del 7% de las 177.780 sembradas en el primer semestre
   ([DANE, anexo de área sembrada](https://www.dane.gov.co/files/operaciones/ENAM/area_sembrada_llanos_Isem26.xlsx)).
   Entre febrero y julio, el paddy verde se vendió en Yopal a 1.264.000 pesos por tonelada en
   promedio, por debajo de los costos de producción
   ([Portafolio, 8 de octubre de 2026](https://www.portafolio.co/economia/agro/arroceros-de-casanare-enfrentan-deudas-por-470-000-millones-y-gobierno-prepara-medidas-de-alivio-financiero-504107)).
   Es 6,5% menos que el precio que usa el modelo, y el precio al productor acumula una caída
   cercana al 30% desde 2023
   ([La República](https://www.larepublica.co/economia/productores-piden-subsidios-por-una-caida-de-30-en-el-precio-del-arroz-desde-2023-4494818)).
3. **Lo que dice el modelo.** Con el mismo crédito y el mismo escenario de finca:

| | Precio de 2025-I (1.352.000) | Precio de 2026 (1.264.000) |
| --- | ---: | ---: |
| Ingreso con una cosecha normal (pesos por hectárea) | 7.152.928 | 6.687.353 |
| Caída de la cosecha que aguanta el crédito | 18,5% | 12,8% |
| Probabilidad de no pagar, departamento, sin seguro | 0,95% | 4,1% |
| Probabilidad de no pagar, finca, sin seguro | 21,7% | 27,2% |
| Pequeño productor con seguro de 85% | 0% | 28,6% |
| Pequeño productor con seguro de 90% | 0% | 0% |
| Mediano productor con seguro de 90% | 0% | 35,2% |

El seguro paga toneladas, no precio. Con el precio de 2026, una cosecha normal deja 6.687.353
pesos por hectárea, menos de lo que cuesta producirla (6.719.257), y el seguro no paga nada. Al
pequeño productor, el seguro de 85% lo protege solo si el precio no baja de 1.316.124 pesos por
tonelada, 2,7% menos que el del modelo. El detalle está en `notebooks/06_default_probability.ipynb`.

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

## Cómo correrlo

Requiere Python 3.14; las versiones de las librerías están en `requirements.txt`. Los datos
crudos ya están en `data/raw/`. Desde la raíz del repositorio:

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows. En macOS o Linux: source .venv/bin/activate
pip install -r requirements.txt

python src/load_enam.py         # rendimientos de la ENAM
python src/load_ideam.py        # lluvia diaria del IDEAM
python src/load_oni.py          # índice ONI
```

Los tres scripts crean la base `data/processed/agro.duckdb`. Después se corren los notebooks
en orden, de `01_explore.ipynb` a `06_default_probability.ipynb`. Los parámetros del cultivo
(precio, costo, umbral, recargo, gastos y crédito) están en `config/crops.csv`, y los del
subsidio en `config/subsidy.csv`.

## Referencias

- Johnston, B. F., y Mellor, J. W. (1961). The Role of Agriculture in Economic Development.
  *The American Economic Review*, 51(4), 566–593.
