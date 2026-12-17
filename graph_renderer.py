import math
import tkinter as tk
from graph_layout import distribuir_nodos


class GraphRenderer:
    """Dibuja nodos, conexiones y la ruta seleccionada en un Canvas."""

    NODE_RADIUS = 23

    def __init__(self, canvas, network):
        self.canvas = canvas
        self.network = network
        self.camino = []
        self.seleccion = None

    def set_camino(self, camino):
        self.camino = camino or []

    def set_seleccion(self, node_id):
        self.seleccion = node_id

    def dibujar(self):
        self.canvas.delete("all")
        width = max(self.canvas.winfo_width(), 500)
        height = max(self.canvas.winfo_height(), 350)
        distribuir_nodos(self.network, width, height)

        posiciones = {
            node_id: (n.x, n.y)
            for node_id, n in self.network.nodos.items()
        }
        ruta = {
            (self.camino[i].node_id, self.camino[i + 1].node_id)
            for i in range(len(self.camino) - 1)
        }

        for conexion in self.network.conexiones:
            a = conexion.start_node.node_id
            b = conexion.end_node.node_id
            x1, y1 = posiciones[a]
            x2, y2 = posiciones[b]
            dx, dy = x2 - x1, y2 - y1
            distancia = max(math.hypot(dx, dy), 1)
            ux, uy = dx / distancia, dy / distancia
            sx = x1 + ux * self.NODE_RADIUS
            sy = y1 + uy * self.NODE_RADIUS
            ex = x2 - ux * self.NODE_RADIUS
            ey = y2 - uy * self.NODE_RADIUS
            activa = (a, b) in ruta
            color = "#d97706" if activa else "#94a3b8"
            grosor = 4 if activa else 2
            self.canvas.create_line(
                sx, sy, ex, ey, fill=color, width=grosor, arrow=tk.LAST
            )
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            self.canvas.create_rectangle(
                mx - 18, my - 12, mx + 18, my + 12,
                fill="#ffffff", outline=""
            )
            self.canvas.create_text(
                mx, my, text=f"{conexion.weight:g}",
                fill="#334155", font=("Arial", 10, "bold")
            )

        for node_id, nodo in self.network.nodos.items():
            x, y = posiciones[node_id]
            en_ruta = any(n.node_id == node_id for n in self.camino)
            seleccionado = node_id == self.seleccion
            fill = "#f59e0b" if en_ruta else ("#0f766e" if seleccionado else "#2563eb")
            self.canvas.create_oval(
                x - self.NODE_RADIUS, y - self.NODE_RADIUS,
                x + self.NODE_RADIUS, y + self.NODE_RADIUS,
                fill=fill, outline="#0f172a" if seleccionado else "#1e293b", width=3 if seleccionado else 1
            )
            self.canvas.create_text(
                x, y, text=node_id, fill="white",
                font=("Arial", 10, "bold")
            )
