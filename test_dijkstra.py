import unittest

from network import Network
from dijkstra import calcular_camino_minimo


class TestDijkstra(unittest.TestCase):
    def setUp(self):
        self.red = Network()
        for node_id in ("A", "B", "C", "D"):
            self.red.agregar_nodo(node_id)
        self.red.agregar_conexion("A", "B", 2)
        self.red.agregar_conexion("B", "D", 5)
        self.red.agregar_conexion("A", "C", 4)
        self.red.agregar_conexion("C", "D", 1)

    def test_camino_minimo(self):
        camino, coste = calcular_camino_minimo(self.red, "A", "D")
        self.assertEqual([n.node_id for n in camino], ["A", "C", "D"])
        self.assertEqual(coste, 5)

    def test_sin_camino(self):
        camino, coste = calcular_camino_minimo(self.red, "D", "A")
        self.assertEqual(camino, [])
        self.assertEqual(coste, float("inf"))

    def test_origen_igual_destino(self):
        camino, coste = calcular_camino_minimo(self.red, "A", "A")
        self.assertEqual([n.node_id for n in camino], ["A"])
        self.assertEqual(coste, 0)


if __name__ == "__main__":
    unittest.main()
