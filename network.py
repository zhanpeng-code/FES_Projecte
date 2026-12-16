from node import Node
from connection import Connection


class Network:

    def __init__(self):
        # Diccionario de nodos y lista de conexiones
        self.nodos = {}
        self.conexiones = []

    def agregar_nodo(self, id_nodo, x=0, y=0):

        # Comprobar si el nodo ya existe
        if id_nodo in self.nodos:
            raise ValueError(f"El nodo {id_nodo} ya existe")

        # Crear y almacenar el nodo
        nodo = Node(id_nodo, x, y)
        self.nodos[id_nodo] = nodo

        return nodo

    def eliminar_nodo(self, id_nodo):

        # Comprobar si el nodo existe
        if id_nodo not in self.nodos:
            raise ValueError(f"El nodo {id_nodo} no existe")

        nodo = self.nodos[id_nodo]

        # Eliminar todas las conexiones relacionadas con el nodo
        self.conexiones = [
            conexion for conexion in self.conexiones
            if conexion.start_node != nodo
            and conexion.end_node != nodo
        ]

        del self.nodos[id_nodo]

    def obtener_nodo(self, id_nodo):
        for key, value in self.nodos.items():
            if key == id_nodo:
                return value
        return None

    def agregar_conexion(self, id_inicio, id_final, peso):

        nodo_inicio = self.obtener_nodo(id_inicio)
        nodo_final = self.obtener_nodo(id_final)

        # Comprobar que ambos nodos existen
        if nodo_inicio is None or nodo_final is None:
            raise ValueError("Ambos nodos deben existir")

        # Evitar conexiones de un nodo consigo mismo
        if id_inicio == id_final:
            raise ValueError("Un nodo no puede conectarse a sí mismo")

        # Comprobar que el peso sea válido
        if peso < 0:
            raise ValueError("El peso no puede ser negativo")

        # Comprobar que la conexión no exista
        for conexion in self.conexiones:
            if (
                conexion.start_node == nodo_inicio
                and conexion.end_node == nodo_final
            ):
                raise ValueError("La conexión ya existe")

        # Crear y almacenar la conexión dirigida
        conexion = Connection(nodo_inicio, nodo_final, peso)
        self.conexiones.append(conexion)

        return conexion

    def eliminar_conexion(self, id_inicio, id_final):

        nodo_inicio = self.obtener_nodo(id_inicio)
        nodo_final = self.obtener_nodo(id_final)

        # Comprobar que ambos nodos existen
        if nodo_inicio is None or nodo_final is None:
            raise ValueError("Ambos nodos deben existir")

        # Buscar y eliminar la conexión dirigida
        for conexion in self.conexiones:
            if (
                conexion.start_node == nodo_inicio
                and conexion.end_node == nodo_final
            ):
                self.conexiones.remove(conexion)
                return

        raise ValueError("La conexión no existe")

    def obtener_vecinos(self, id_nodo):

        nodo = self.obtener_nodo(id_nodo)

        if nodo is None:
            raise ValueError(f"El nodo {id_nodo} no existe")

        vecinos = []

        # Obtener solamente las conexiones salientes
        for conexion in self.conexiones:
            if conexion.start_node == nodo:
                vecinos.append(
                    (conexion.end_node, conexion.weight)
                )

        return vecinos

    def obtener_conexiones(self):

        return self.conexiones