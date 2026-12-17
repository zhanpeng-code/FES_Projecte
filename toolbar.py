import tkinter as tk


class Toolbar(tk.Frame):
    def __init__(self, parent, actions):
        super().__init__(parent, bg="#e2e8f0", padx=8, pady=8)
        botones = [
            ("↖ Seleccionar / mover", "select"),
            ("＋ Añadir nodo", "add_node"),
            ("↗ Conectar", "add_edge"),
            ("⌫ Eliminar", "delete"),
            ("◎ Elegir origen", "start"),
            ("◎ Elegir destino", "end"),
            ("Calcular ruta", "route"),
            ("Guardar", "save"),
            ("Abrir", "open"),
            ("Limpiar", "clear"),
        ]
        for texto, clave in botones:
            tk.Button(self, text=texto, command=actions[clave], relief="flat",
                      padx=7, pady=7, bg="#ffffff", activebackground="#dbeafe",
                      cursor="hand2").pack(side="left", padx=2)
