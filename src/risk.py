"""Funciones de riesgo reutilizables para cualquier cultivo y región.

En este módulo no se escribe ningún cultivo ni región: siempre entran como
parámetros o desde config/crops.csv.
"""
import numpy as np
import pandas as pd
from scipy import stats


def detrend(df: pd.DataFrame, degree: int = 1, by: str | None = "semester") -> pd.DataFrame:
    """Ajusta una tendencia al rendimiento en el tiempo y mide cuánto se aleja cada periodo.

    df debe tener las columnas `year` y `yield_t_ha` (y la columna `by`, si se usa).
    Se ajusta una tendencia distinta para cada valor de `by` (por ejemplo, el
    semestre I y el semestre II). Para datos anuales, usa by=None.

    Devuelve una copia de df con dos columnas nuevas:
      trend      rendimiento esperado para ese año (t/ha)
      deviation  yield_t_ha / trend - 1  (-0.15 = 15% por debajo de la tendencia)
    """
    out = df.copy()
    out["trend"] = np.nan

    if by is None:
        groups = pd.Series("all", index=out.index)
    else:
        groups = out[by]

    for value in groups.unique():
        rows = groups == value
        coefs = np.polyfit(out.loc[rows, "year"], out.loc[rows, "yield_t_ha"], deg=degree)
        out.loc[rows, "trend"] = np.polyval(coefs, out.loc[rows, "year"])

    out["deviation"] = out["yield_t_ha"] / out["trend"] - 1
    return out


def loss_frequency(deviation: np.ndarray | pd.Series, threshold: float) -> float:
    """Proporción de periodos con siniestro: desvío por debajo de threshold - 1.

    deviation puede ser la columna de desvíos históricos o un arreglo de desvíos
    simulados. Con threshold=0.85, un periodo es malo si rinde menos del 85% de
    su tendencia.
    """
    deviation = np.asarray(deviation)
    return float((deviation < threshold - 1).mean())


def loss_severity(deviation: np.ndarray | pd.Series, threshold: float, trend=1.0) -> float:
    """Pérdida promedio cuando hay siniestro: lo que falta para llegar al umbral.

    En cada periodo es (threshold - 1 - deviation) * trend, que es lo mismo que
    threshold * trend - rendimiento real. trend puede ser un número (una tendencia
    de referencia) o una columna con la tendencia de cada periodo. Con trend=1, la
    severidad sale como fracción de la tendencia. Si no hay siniestros, devuelve nan.
    """
    deviation = np.asarray(deviation)
    shortfall = (threshold - 1 - deviation) * np.asarray(trend)
    bad = deviation < threshold - 1
    if not bad.any():
        return float("nan")
    return float(shortfall[bad].mean())


def simulate_deviations(deviation: np.ndarray | pd.Series, dist=stats.norm,
                        n: int = 100_000, seed: int = 42) -> np.ndarray:
    """Ajusta una distribución a los desvíos y simula n periodos nuevos.

    dist es cualquier distribución continua de scipy.stats (stats.norm,
    stats.skewnorm...). La semilla hace que la simulación dé lo mismo cada vez.
    """
    params = dist.fit(deviation)
    rng = np.random.default_rng(seed)
    return dist.rvs(*params, size=n, random_state=rng)


def payout(deviation: np.ndarray | pd.Series, threshold: float, trend, price: float,
           sum_insured: float = np.inf) -> np.ndarray:
    """Pago del seguro por hectárea en cada periodo.

    Paga lo que falta para llegar a threshold * trend, multiplicado por el precio:
    max(0, threshold - 1 - deviation) * trend * price, con tope en sum_insured.
    El umbral funciona como deducible y sum_insured como límite.
    trend puede ser un número (desvíos simulados) o la columna con la tendencia
    de cada periodo (historia). Sin sum_insured, el pago no tiene tope.
    Un desvío menor que -1 se toma como -1: no se puede perder más que toda la cosecha.
    """
    deviation = np.maximum(np.asarray(deviation), -1.0)
    trend = np.asarray(trend)
    return np.minimum(np.maximum(0, threshold - 1 - deviation) * trend * price, sum_insured)


def pure_premium(deviation: np.ndarray | pd.Series, threshold: float, trend, price: float,
                 sum_insured: float = np.inf) -> float:
    """Prima pura por hectárea y por periodo: el promedio de payout()."""
    return float(payout(deviation, threshold, trend, price, sum_insured).mean())


def commercial_premium(pure, loading: float = 0.20, expenses: float = 0.25):
    """Prima comercial: la prima pura más el recargo y los gastos.

    pure * (1 + loading) / (1 - expenses). loading es el margen por incertidumbre;
    expenses son los gastos como fracción de la prima cobrada, por eso se divide.
    Los valores por defecto son los supuestos del proyecto; el notebook pasa los
    de config/crops.csv.
    """
    return pure * (1 + loading) / (1 - expenses)


def net_premium(commercial, sum_insured: float, subsidy_rate: float, premium_cap: float = 0.10):
    """Prima neta que paga el productor después del subsidio (ISA).

    El subsidio es subsidy_rate * min(commercial, premium_cap * sum_insured): se
    calcula sobre la prima comercial, pero solo hasta el tope (10% del valor
    asegurado en el segundo semestre de 2026).
    """
    return commercial - subsidy_rate * np.minimum(commercial, premium_cap * sum_insured)


def harvest_income(deviation: np.ndarray | pd.Series, trend, price: float,
                   threshold: float | None = None, premium: float = 0.0,
                   sum_insured: float = np.inf) -> np.ndarray:
    """Ingreso por hectárea en cada periodo, con o sin seguro.

    Sin seguro: trend * (1 + deviation) * price. Con threshold, se le suma el pago
    del seguro (payout()) y se le resta premium, la prima neta que paga el productor.
    Un desvío menor que -1 se toma como -1: el rendimiento no puede ser negativo.
    """
    deviation = np.maximum(np.asarray(deviation), -1.0)
    income = np.asarray(trend) * (1 + deviation) * price
    if threshold is not None:
        income = income + payout(deviation, threshold, trend, price, sum_insured) - premium
    return income


def default_probability(deviation: np.ndarray | pd.Series, trend, price: float, due: float,
                        threshold: float | None = None, premium: float = 0.0,
                        sum_insured: float = np.inf) -> float:
    """Probabilidad de no pagar el crédito: proporción de periodos en que el ingreso no alcanza.

    due es la cuota del crédito por hectárea, que se paga de una vez a la cosecha.
    Sin threshold, el productor no tiene seguro (ver harvest_income()).
    """
    income = harvest_income(deviation, trend, price, threshold, premium, sum_insured)
    return float(np.mean(income < due))


def expected_unpaid(deviation: np.ndarray | pd.Series, trend, price: float, due: float,
                    threshold: float | None = None, premium: float = 0.0,
                    sum_insured: float = np.inf) -> float:
    """Lo que queda sin pagar del crédito en promedio, por hectárea.

    Promedio de max(0, due - ingreso): los periodos en que el ingreso alcanza cuentan como 0.
    Es la pérdida esperada del crédito antes de recuperaciones (garantías, cobro,
    refinanciación). No es el expected shortfall (CVaR) de la gestión de riesgos, que
    promedia solo las pérdidas de la cola.
    """
    income = harvest_income(deviation, trend, price, threshold, premium, sum_insured)
    return float(np.maximum(due - income, 0).mean())