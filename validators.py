import math


def validar_identificador(valor):
    valor = str(valor).strip()
    if not valor:
        raise ValueError("Escribe un identificador.")
    return valor


def validar_coste(valor):
    try:
        coste = float(valor)
    except (TypeError, ValueError):
        raise ValueError("El coste debe ser numerico.")
    if not math.isfinite(coste) or coste < 0:
        raise ValueError("El coste debe ser finito y no negativo.")
    return coste
