
import math


def validar_identificador(valor):
    """Comprueba que el identificador no este vacio."""
    if valor is None:
        raise ValueError("El identificador no puede estar vacio.")

    identificador = str(valor).strip()

    if not identificador:
        raise ValueError("El identificador no puede estar vacio.")

    return identificador


def validar_coste(valor):
    """Comprueba que el coste sea un numero finito no negativo."""
    try:
        coste = float(valor)
    except (TypeError, ValueError):
        raise ValueError("El coste debe ser numerico.")

    if not math.isfinite(coste) or coste < 0:
        raise ValueError("El coste debe ser finito y no negativo.")

    return coste
