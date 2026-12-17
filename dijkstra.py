
from network import Network
from dijkstra import calcular_camino_minimo

# Crear una red
red = Network()

# Crear nodos
red.agregar_nodo("A")
red.agregar_nodo("B")
red.agregar_nodo("C")
red.agregar_nodo("D")

# Crear conexiones dirigidas
red.agregar_conexion("A", "B", 2)
red.agregar_conexion("B", "D", 5)
red.agregar_conexion("A", "C", 4)
red.agregar_conexion("C", "D", 1)

# Calcular el camino mínimo
camino, coste = calcular_camino_minimo(red, "A", "D")

# Mostrar resultados
print("Camino:", " -> ".join(n.node_id for n in camino))
print("Coste total:", coste)
