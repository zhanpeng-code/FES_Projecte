import tkinter as tk
from tkinter import filedialog, messagebox
import math

from network import Network
from dijkstra import calcular_camino_minimo
from graph_renderer import GraphRenderer
from toolbar import Toolbar
from sidebar import Sidebar
from file_manager import guardar_red, cargar_red
from styles import APP_TITLE, BG


class MainWindow:
    """Ventana principal con edicion directa mediante el raton."""

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1180x760")
        self.root.minsize(900, 600)
        self.root.configure(bg=BG)

        self.network = Network()
        self.camino = []
        self.mode = "select"
        self.edge_first = None
        self.drag_node = None
        self.drag_offset = (0, 0)
        self.route_start = None
        self.route_end = None
        self.weight_entry = None
        self.weight_target = None
        self.selected_node = None

        actions = {
            "select": lambda: self.set_mode("select"),
            "add_node": lambda: self.set_mode("add_node"),
            "add_edge": lambda: self.set_mode("add_edge"),
            "delete": lambda: self.set_mode("delete"),
            "start": lambda: self.set_mode("start"),
            "end": lambda: self.set_mode("end"),
            "route": self.calcular_ruta_seleccionada,
            "save": self.guardar,
            "open": self.abrir,
            "clear": self.limpiar,
        }
        Toolbar(root, actions).pack(fill="x")

        body = tk.Frame(root, bg=BG)
        body.pack(fill="both", expand=True, padx=10, pady=10)
        self.canvas = tk.Canvas(body, bg="#ffffff", highlightthickness=1,
                                highlightbackground="#cbd5e1", cursor="crosshair")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda event: self.redibujar())
        self.canvas.bind("<Button-1>", self.al_hacer_click)
        self.canvas.bind("<B1-Motion>", self.al_arrastrar)
        self.canvas.bind("<ButtonRelease-1>", self.al_soltar)
        self.canvas.bind("<Double-Button-1>", self.al_doble_click)

        self.sidebar = Sidebar(body, self.network, self.calcular_ruta)
        self.sidebar.pack(side="right", fill="y", padx=(10, 0))
        self.renderer = GraphRenderer(self.canvas, self.network)

        self.estado = tk.Label(root, text="Modo seleccionar: arrastra los nodos para moverlos.",
                               bg=BG, fg="#475569", anchor="w", padx=12)
        self.estado.pack(fill="x", side="bottom", pady=5)
        self.redibujar()

    def set_mode(self, mode):
        self._cerrar_editor_peso()
        self.mode = mode
        self.edge_first = None
        instrucciones = {
            "select": "Seleccionar / mover: arrastra cualquier nodo.",
            "add_node": "Añadir nodo: haz clic en un espacio vacío del lienzo.",
            "add_edge": "Conectar: haz clic en el nodo de origen y luego en el destino.",
            "delete": "Eliminar: haz clic en un nodo o cerca de una conexión.",
            "start": "Elegir origen: haz clic en el nodo inicial.",
            "end": "Elegir destino: haz clic en el nodo final.",
        }
        self.estado.config(text=instrucciones[mode])

    def _nodo_en(self, x, y):
        for nodo in reversed(list(self.network.nodos.values())):
            if math.hypot(nodo.x - x, nodo.y - y) <= self.renderer.NODE_RADIUS + 5:
                return nodo
        return None

    @staticmethod
    def _distancia_segmento(px, py, x1, y1, x2, y2):
        dx, dy = x2 - x1, y2 - y1
        if dx == 0 and dy == 0:
            return math.hypot(px - x1, py - y1)
        t = max(0, min(1, ((px-x1)*dx + (py-y1)*dy) / (dx*dx + dy*dy)))
        return math.hypot(px - (x1+t*dx), py - (y1+t*dy))

    def _conexion_en(self, x, y):
        for c in reversed(self.network.conexiones):
            if self._distancia_segmento(x, y, c.start_node.x, c.start_node.y,
                                        c.end_node.x, c.end_node.y) < 9:
                return c
        return None

    def al_hacer_click(self, event):
        x, y = event.x, event.y
        nodo = self._nodo_en(x, y)
        if self.mode == "add_node":
            nuevo_id = self._siguiente_id()
            try:
                self.network.agregar_nodo(nuevo_id, x, y)
                self.camino = []
                self.redibujar()
                self.estado.config(text=f"Nodo {nuevo_id} creado. Puedes arrastrarlo para moverlo.")
            except ValueError as error:
                messagebox.showerror("Error", str(error))
            return
        if self.mode == "add_edge":
            if not nodo:
                self.estado.config(text="Haz clic directamente sobre un nodo.")
                return
            if self.edge_first is None:
                self.edge_first = nodo
                self.renderer.set_seleccion(nodo.node_id)
                self.redibujar()
                self.estado.config(text=f"Origen {nodo.node_id} seleccionado. Ahora elige el destino.")
            elif nodo == self.edge_first:
                self.edge_first = None
                self.redibujar()
                self.estado.config(text="Selección cancelada. Elige el nodo de origen.")
            else:
                self._mostrar_editor_peso(self.edge_first, nodo, x, y)
            return
        if self.mode == "delete":
            try:
                if nodo:
                    self.network.eliminar_nodo(nodo.node_id)
                    self.estado.config(text=f"Nodo {nodo.node_id} y sus conexiones eliminados.")
                else:
                    c = self._conexion_en(x, y)
                    if c:
                        a, b = c.start_node.node_id, c.end_node.node_id
                        self.network.eliminar_conexion(a, b)
                        self.estado.config(text=f"Conexión {a} → {b} eliminada.")
                    else:
                        return
                self.camino = []
                self.redibujar()
            except ValueError as error:
                messagebox.showerror("Error", str(error))
            return
        if self.mode in ("start", "end"):
            if not nodo:
                self.estado.config(text="Haz clic sobre un nodo para seleccionarlo.")
                return
            if self.mode == "start":
                self.route_start = nodo.node_id
                self.sidebar.origen.set(nodo.node_id)
                self.estado.config(text=f"Origen seleccionado: {nodo.node_id}. Ahora elige destino.")
            else:
                self.route_end = nodo.node_id
                self.sidebar.destino.set(nodo.node_id)
                self.estado.config(text=f"Destino seleccionado: {nodo.node_id}.")
            self.redibujar()
            return
        if nodo:
            self.selected_node = nodo.node_id
            self.drag_node = nodo
            self.drag_offset = (nodo.x - x, nodo.y - y)
            self.renderer.set_seleccion(nodo.node_id)
            self.redibujar()

    def al_arrastrar(self, event):
        if self.mode == "select" and self.drag_node:
            self.drag_node.x = max(30, event.x + self.drag_offset[0])
            self.drag_node.y = max(30, event.y + self.drag_offset[1])
            self.redibujar()

    def al_soltar(self, event):
        self.drag_node = None

    def al_doble_click(self, event):
        nodo = self._nodo_en(event.x, event.y)
        if nodo:
            from tkinter import simpledialog
            nuevo = simpledialog.askstring("Renombrar nodo", "Nuevo identificador:",
                                           initialvalue=nodo.node_id, parent=self.root)
            if nuevo is None:
                return
            nuevo = nuevo.strip()
            if not nuevo or (nuevo != nodo.node_id and nuevo in self.network.nodos):
                messagebox.showwarning("Nombre no válido", "El nombre está vacío o ya existe.")
                return
            viejo = nodo.node_id
            if nuevo != viejo:
                # Mantener las referencias de conexiones al mismo objeto.
                del self.network.nodos[viejo]
                nodo.node_id = nuevo
                self.network.nodos[nuevo] = nodo
                self.camino = []
                self.redibujar()

    def _siguiente_id(self):
        i = 0
        while True:
            candidato = chr(65 + i) if i < 26 else f"N{i-25}"
            if candidato not in self.network.nodos:
                return candidato
            i += 1

    def _mostrar_editor_peso(self, origen, destino, x, y):
        self._cerrar_editor_peso()
        self.edge_first = None
        self.weight_target = (origen.node_id, destino.node_id)
        self.estado.config(text=f"Conexión {origen.node_id} → {destino.node_id}: escribe el coste y pulsa Enter.")
        self.weight_entry = tk.Entry(self.canvas, width=8, justify="center", font=("Arial", 12))
        self.weight_entry.insert(0, "1")
        self.canvas.create_window(x, y, window=self.weight_entry, tags="weight_editor")
        self.weight_entry.bind("<Return>", self._confirmar_peso)
        self.weight_entry.bind("<Escape>", lambda e: self._cerrar_editor_peso())
        self.weight_entry.focus_set()
        self.weight_entry.selection_range(0, tk.END)

    def _confirmar_peso(self, event=None):
        if not self.weight_entry or not self.weight_target:
            return
        valor = self.weight_entry.get().strip()
        try:
            peso = float(valor)
            inicio, final = self.weight_target
            self.network.agregar_conexion(inicio, final, peso)
            self.camino = []
            self._cerrar_editor_peso()
            self.redibujar()
            self.estado.config(text=f"Conexión {inicio} → {final} creada (coste {peso:g}).")
        except (ValueError, TypeError) as error:
            messagebox.showerror("Coste no válido", str(error))

    def _cerrar_editor_peso(self):
        if self.weight_entry:
            self.weight_entry.destroy()
            self.weight_entry = None
        self.weight_target = None

    def redibujar(self):
        self.renderer.set_camino(self.camino)
        self.renderer.set_seleccion(self.edge_first.node_id if self.edge_first else self.selected_node)
        self.renderer.dibujar()
        self.sidebar.actualizar_nodos()

    def calcular_ruta_seleccionada(self):
        inicio = self.route_start or self.sidebar.origen.get()
        final = self.route_end or self.sidebar.destino.get()
        if not inicio or not final:
            messagebox.showinfo("Faltan datos", "Crea nodos y selecciona origen y destino.")
            return
        self.calcular_ruta(inicio, final)

    def calcular_ruta(self, inicio, final):
        try:
            self.camino, coste = calcular_camino_minimo(self.network, inicio, final)
            if not self.camino:
                texto = f"No existe una ruta de {inicio} a {final}."
            else:
                ids = " → ".join(n.node_id for n in self.camino)
                texto = f"Ruta: {ids}\nCoste total: {coste:g}"
            self.sidebar.mostrar_resultado(texto)
            self.estado.config(text=texto.replace("\n", " | "))
            self.redibujar()
        except ValueError as error:
            messagebox.showerror("No se pudo calcular", str(error))

    def guardar(self):
        ruta = filedialog.asksaveasfilename(defaultextension=".json",
            filetypes=[("Archivo JSON", "*.json")], title="Guardar red")
        if ruta:
            try:
                guardar_red(self.network, ruta)
                self.estado.config(text=f"Red guardada: {ruta}")
            except (OSError, ValueError) as error:
                messagebox.showerror("Error al guardar", str(error))

    def abrir(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivo JSON", "*.json")], title="Abrir red")
        if ruta:
            try:
                self.network = cargar_red(ruta)
                self.sidebar.network = self.network
                self.renderer.network = self.network
                self.camino = []
                self.route_start = self.route_end = None
                self.redibujar()
                self.estado.config(text=f"Red cargada: {ruta}")
            except (OSError, ValueError, KeyError, TypeError) as error:
                messagebox.showerror("Error al abrir", str(error))

    def limpiar(self):
        if messagebox.askyesno("Confirmar", "¿Eliminar todos los nodos y conexiones?"):
            self.network.limpiar()
            self.camino = []
            self.route_start = self.route_end = None
            self.sidebar.mostrar_resultado("Red vacía.")
            self.redibujar()
            self.estado.config(text="Red vaciada.")
