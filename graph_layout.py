import math


def distribuir_nodos(network, width, height, margin=65):
    """Coloca nodos en circulo si todos siguen en la posicion inicial."""
    nodos = list(network.nodos.values())
    if not nodos:
        return
    if any(n.x != 0 or n.y != 0 for n in nodos):
        return

    cx, cy = width / 2, height / 2
    radius = max(50, min(width, height) / 2 - margin)
    total = len(nodos)
    for index, nodo in enumerate(nodos):
        angle = -math.pi / 2 + 2 * math.pi * index / total
        nodo.x = cx + radius * math.cos(angle)
        nodo.y = cy + radius * math.sin(angle)
