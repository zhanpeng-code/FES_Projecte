
import math
import tkinter as tk

from graph_layout import distribuir_nodos


class GraphRenderer:
    """Dibuja una red interactiva en el Canvas."""

    NODE_RADIUS = 23
    GRID_SIZE = 25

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

        # Fondo y cuadrícula
        self.canvas.configure(bg="#f8fafc")

        for x in range(0, width, self.GRID_SIZE):
            self.canvas.create_line(
                x, 0, x, height,
                fill="#e2e8f0", width=1
            )

        for y in range(0, height, self.GRID_SIZE):
            self.canvas.create_line(
                0, y, width, y,
                fill="#e2e8f0", width=1
            )

        # Mensaje cuando la red está vacía
        if not self.network.nodos:
            self.canvas.create_text(
                width / 2,
                height / 2 - 20,
                text="Tu red está vacía",
                fill="#475569",
                font=("Arial", 20, "bold")
            )
            self.canvas.create_text(
                width / 2,
                height / 2 + 20,
                text="Pulsa '+ Añadir nodo' y haz clic en el lienzo",
                fill="#64748b",
                font=("Arial", 12)
            )
            return

        distribuir_nodos(self.network, width, height)

        posiciones = {
            node_id: (n.x, n.y)
            for node_id, n in self.network.nodos.items()
        }

        ruta = {
            (self.camino[i].node_id, self.camino[i + 1].node_id)
            for i in range(len(self.camino) - 1)
        }

        # Dibujar conexiones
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

            color = "#16a34a" if activa else "#94a3b8"
            grosor = 4 if activa else 2

            self.canvas.create_line(
                sx, sy, ex, ey,
                fill=color,
                width=grosor,
                arrow=tk.LAST,
                arrowshape=(12, 15, 5)
            )

            mx, my = (x1 + x2) / 2, (y1 + y2) / 2

            self.canvas.create_rectangle(
                mx - 20, my - 13,
                mx + 20, my + 13,
                fill="#ffffff",
                outline="#cbd5e1"
            )

            self.canvas.create_text(
                mx, my,
                text=f"{conexion.weight:g}",
                fill="#0f172a",
                font=("Arial", 10, "bold")
            )

        # Dibujar nodos
        for node_id, nodo in self.network.nodos.items():
            x, y = posiciones[node_id]

            en_ruta = any(
                n.node_id == node_id for n in self.camino
            )

            seleccionado = node_id == self.seleccion

            if en_ruta:
                fill = "#16a34a"
            elif seleccionado:
                fill = "#0f766e"
            else:
                fill = "#2563eb"

            self.canvas.create_oval(
                x - self.NODE_RADIUS,
                y - self.NODE_RADIUS,
                x + self.NODE_RADIUS,
                y + self.NODE_RADIUS,
                fill=fill,
                outline="#ffffff",
                width=3
            )

            self.canvas.create_text(
                x, y,
                text=node_id,
                fill="white",
                font=("Arial", 11, "bold")
            )
