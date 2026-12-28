from math import sqrt


def wilson(succes, n, z=1.96):
    """(taux, marge) à 95 %. La marge est la demi-largeur de l'intervalle de Wilson,
    qui reste non nulle quand le taux vaut 0 ou 1 (intervalle centré différemment du taux)."""
    if n == 0:
        return 0.0, 1.0
    p = succes / n
    marge = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return p, marge
