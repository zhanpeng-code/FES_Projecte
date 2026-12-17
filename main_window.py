import tkinter as tk
from tkinter import filedialog, messagebox

from network import Network
from dijkstra import calcular_camino_minimo
from graph_renderer import GraphRenderer
from toolbar import Toolbar
from sidebar import Sidebar
from file_manager import guardar_red, cargar_red
from dialogs import pedir_nodo, pedir_conexion
from styles import APP_TITLE, BG


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1100x700")
        self.root.minsize(850, 550)
        self.root.configure(bg=BG)

        self.network = Network()
        self.camino = []

        actions = {
            "add_node": self.agregar_nodo,
            "delete_node": self.eliminar_nodo,
            "add_edge": self.agregar_conexion,
            "delete_edge": self.eliminar_conexion,
            "route": self.calcular_ruta_desde_dialogo,
            "save": self.guardar,
            "open": self.abrir,
            "clear": self.limpiar,
        }
        Toolbar(root, actions).pack(fill="x")

        body = tk.Frame(root, bg=BG)
        body.pack(fill="both", expand=True, padx=10, pady=10)

        self.canvas = tk.Canvas(body, bg="#ffffff", highlightthickness=1,
                                highlightbackground="#cbd5e1")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda event: self.redibujar())

        self.sidebar = Sidebar(body, self.network, self.calcular_ruta)
        self.sidebar.pack(side="right", fill="y", padx=(10, 0))
        self.renderer = GraphRenderer(self.canvas, self.network)

        self.estado = tk.Label(root, text="Listo. Crea nodos y conexiones.",
                               bg=BG, fg="#475569", anchor="w", padx=12)
        self.estado.pack(fill="x", side="bottom", pady=5)

    def redibujar(self):
        self.renderer.set_camino(self.camino)
        self.renderer.dibujar()
        self.sidebar.actualizar_nodos()

    def agregar_nodo(self):
        node_id = pedir_nodo(self.root)
        if node_id is None:
            return
        try:
            self.network.agregar_nodo(node_id)
            self.camino = []
            self.redibujar()
            self.estado.config(text=f"Nodo {node_id} añadido.")
        except ValueError as error:
            messagebox.showerror("No se pudo añadir", str(error))

    def eliminar_nodo(self):
        node_id = pedir_nodo(self.root, "Eliminar nodo")
        if node_id is None:
            return
        try:
            self.network.eliminar_nodo(node_id)
            self.camino = []
            self.redibujar()
            self.estado.config(text=f"Nodo {node_id} eliminado.")
        except ValueError as error:
            messagebox.showerror("No se pudo eliminar", str(error))

    def agregar_conexion(self):
        datos = pedir_conexion(self.root, self.network)
        if datos is None:
            return
        try:
            self.network.agregar_conexion(*datos)
            self.camino = []
            self.redibujar()
            self.estado.config(text=f"Conexion {datos[0]} -> {datos[1]} añadida.")
        except ValueError as error:
            messagebox.showerror("No se pudo añadir", str(error))

    def eliminar_conexion(self):
        ids = list(self.network.nodos.keys())
        if len(ids) < 2:
            messagebox.showinfo("Informacion", "No hay suficientes nodos.")
            return
        from tkinter import simpledialog
        inicio = simpledialog.askstring("Eliminar conexion", "Nodo de origen:")
        if inicio is None:
            return
        final = simpledialog.askstring("Eliminar conexion", "Nodo de destino:")
        if final is None:
            return
        try:
            self.network.eliminar_conexion(inicio.strip(), final.strip())
            self.camino = []
            self.redibujar()
            self.estado.config(text=f"Conexion {inicio} -> {final} eliminada.")
        except ValueError as error:
            messagebox.showerror("No se pudo eliminar", str(error))

    def calcular_ruta_desde_dialogo(self):
        self.sidebar.actualizar_nodos()
        self.sidebar._calcular()

    def calcular_ruta(self, inicio, final):
        try:
            self.camino, coste = calcular_camino_minimo(self.network, inicio, final)
            if not self.camino:
                texto = f"No existe una ruta de {inicio} a {final}."
            else:
                ids = " -> ".join(n.node_id for n in self.camino)
                texto = f"Ruta: {ids}\nCoste total: {coste:g}"
            self.sidebar.mostrar_resultado(texto)
            self.estado.config(text=texto.replace("\n", " | "))
            self.redibujar()
        except ValueError as error:
            messagebox.showerror("No se pudo calcular", str(error))

    def guardar(self):
        ruta = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("Archivo JSON", "*.json")],
            title="Guardar red"
        )
        if not ruta:
            return
        try:
            guardar_red(self.network, ruta)
            self.estado.config(text=f"Red guardada: {ruta}")
        except (OSError, ValueError) as error:
            messagebox.showerror("Error al guardar", str(error))

    def abrir(self):
        ruta = filedialog.askopenfilename(
            filetypes=[("Archivo JSON", "*.json")],
            title="Abrir red"
        )
        if not ruta:
            return
        try:
            self.network = cargar_red(ruta)
            self.sidebar.network = self.network
            self.renderer.network = self.network
            self.camino = []
            self.sidebar.mostrar_resultado("Red cargada. Selecciona origen y destino.")
            self.redibujar()
            self.estado.config(text=f"Red cargada: {ruta}")
        except (OSError, ValueError, KeyError, TypeError) as error:
            messagebox.showerror("Error al abrir", str(error))

    def limpiar(self):
        if not messagebox.askyesno("Confirmar", "¿Eliminar todos los nodos y conexiones?"):
            return
        self.network.limpiar()
        self.camino = []
        self.sidebar.mostrar_resultado("Red vacia.")
        self.redibujar()
        self.estado.config(text="Red vaciada.")
