import tkinter as tk


class Toolbar(tk.Frame):
    def __init__(self, parent, actions):
        super().__init__(parent, bg="#e2e8f0", padx=8, pady=8)
        botones = [
            ("Añadir nodo", "add_node"),
            ("Eliminar nodo", "delete_node"),
            ("Añadir conexion", "add_edge"),
            ("Eliminar conexion", "delete_edge"),
            ("Calcular ruta", "route"),
            ("Guardar", "save"),
            ("Abrir", "open"),
            ("Limpiar", "clear"),
        ]
        for texto, clave in botones:
            tk.Button(
                self, text=texto, command=actions[clave],
                relief="flat", padx=9, pady=6,
                bg="#ffffff", activebackground="#dbeafe"
            ).pack(side="left", padx=3)
