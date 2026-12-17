import heapq
from itertools import count


def calcular_camino_minimo(network, id_inicio, id_final):
    """
    Devuelve (lista_de_nodos, coste_total) usando Dijkstra.
    Si no hay ruta, devuelve ([], float("inf")).
    Las conexiones son dirigidas y los costes deben ser no negativos.
    """
    inicio = network.obtener_nodo(id_inicio)
    final = network.obtener_nodo(id_final)
    if inicio is None or final is None:
        raise ValueError("El nodo de origen o destino no existe.")

    distancias = {node_id: float("inf") for node_id in network.nodos}
    anteriores = {}
    distancias[inicio.node_id] = 0

    contador = count()
    cola = [(0, next(contador), inicio.node_id)]
    visitados = set()

    while cola:
        distancia_actual, _, id_actual = heapq.heappop(cola)

        if id_actual in visitados:
            continue
        visitados.add(id_actual)

        if id_actual == final.node_id:
            break

        for vecino, peso in network.obtener_vecinos(id_actual):
            id_vecino = vecino.node_id
            if peso < 0:
                raise ValueError("Dijkstra no admite costes negativos.")
            nueva_distancia = distancia_actual + peso
            if nueva_distancia < distancias[id_vecino]:
                distancias[id_vecino] = nueva_distancia
                anteriores[id_vecino] = id_actual
                heapq.heappush(
                    cola, (nueva_distancia, next(contador), id_vecino)
                )

    coste = distancias[final.node_id]
    if coste == float("inf"):
        return [], coste

    camino_ids = []
    actual = final.node_id
    while actual != inicio.node_id:
        camino_ids.append(actual)
        actual = anteriores[actual]
    camino_ids.append(inicio.node_id)
    camino_ids.reverse()

    return [network.obtener_nodo(node_id) for node_id in camino_ids], coste
