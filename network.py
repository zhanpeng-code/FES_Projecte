
from node import Node
from connection import Connection
from validators import validar_identificador, validar_coste


class Network:
    """Gestiona los nodos y las conexiones de una red dirigida."""

    def __init__(self):
        self.nodos = {}
        self.conexiones = []

    def agregar_nodo(self, id_nodo, x=0, y=0):
        id_nodo = validar_identificador(id_nodo)

        if id_nodo in self.nodos:
            raise ValueError(f"El nodo {id_nodo} ya existe.")

        nodo = Node(id_nodo, x, y)
        self.nodos[id_nodo] = nodo

        return nodo

    def eliminar_nodo(self, id_nodo):
        id_nodo = validar_identificador(id_nodo)

        if id_nodo not in self.nodos:
            raise ValueError(f"El nodo {id_nodo} no existe.")

        nodo = self.nodos[id_nodo]

        self.conexiones = [
            conexion for conexion in self.conexiones
            if conexion.start_node != nodo
            and conexion.end_node != nodo
        ]

        del self.nodos[id_nodo]

    def obtener_nodo(self, id_nodo):
        id_nodo = validar_identificador(id_nodo)
        return self.nodos.get(id_nodo)

    def agregar_conexion(self, id_inicio, id_final, peso):
        id_inicio = validar_identificador(id_inicio)
        id_final = validar_identificador(id_final)

        inicio = self.obtener_nodo(id_inicio)
        final = self.obtener_nodo(id_final)

        if inicio is None or final is None:
            raise ValueError("Los dos nodos deben existir.")

        if id_inicio == id_final:
            raise ValueError("Un nodo no puede conectarse consigo mismo.")

        peso = validar_coste(peso)

        for conexion in self.conexiones:
            if (conexion.start_node == inicio
                    and conexion.end_node == final):
                raise ValueError("Esta conexion ya existe.")

        conexion = Connection(inicio, final, peso)
        self.conexiones.append(conexion)

        return conexion

    def eliminar_conexion(self, id_inicio, id_final):
        id_inicio = validar_identificador(id_inicio)
        id_final = validar_identificador(id_final)

        for conexion in self.conexiones:
            if (conexion.start_node.node_id == id_inicio
                    and conexion.end_node.node_id == id_final):
                self.conexiones.remove(conexion)
                return

        raise ValueError("La conexion no existe.")

    def obtener_vecinos(self, id_nodo):
        nodo = self.obtener_nodo(id_nodo)

        if nodo is None:
            raise ValueError(f"El nodo {id_nodo} no existe.")

        return [
            (conexion.end_node, conexion.weight)
            for conexion in self.conexiones
            if conexion.start_node == nodo
        ]

    def obtener_conexiones(self):
        return list(self.conexiones)

    def limpiar(self):
        self.nodos.clear()
        self.conexiones.clear()
