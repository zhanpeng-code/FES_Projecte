import tkinter as tk
from tkinter import ttk


class Sidebar(tk.Frame):
    def __init__(self, parent, network, on_route):
        super().__init__(parent, bg="#ffffff", padx=12, pady=12)
        self.network = network
        self.on_route = on_route

        tk.Label(self, text="Calcular ruta", bg="#ffffff",
                 font=("Arial", 13, "bold")).pack(anchor="w", pady=(0, 10))
        tk.Label(self, text="Origen", bg="#ffffff").pack(anchor="w")
        self.origen = ttk.Combobox(self, state="readonly", width=18)
        self.origen.pack(fill="x", pady=(2, 8))
        tk.Label(self, text="Destino", bg="#ffffff").pack(anchor="w")
        self.destino = ttk.Combobox(self, state="readonly", width=18)
        self.destino.pack(fill="x", pady=(2, 10))
        tk.Button(self, text="Buscar camino minimo", command=self._calcular,
                  bg="#2563eb", fg="white", relief="flat",
                  pady=7).pack(fill="x")
        tk.Label(self, text="Resultado", bg="#ffffff",
                 font=("Arial", 12, "bold")).pack(anchor="w", pady=(20, 6))
        self.resultado = tk.Label(
            self, text="Todavia no se ha calculado ninguna ruta.",
            bg="#ffffff", fg="#475569", justify="left",
            wraplength=220, anchor="nw"
        )
        self.resultado.pack(fill="x", anchor="w")

    def actualizar_nodos(self):
        ids = list(self.network.nodos.keys())
        self.origen["values"] = ids
        self.destino["values"] = ids
        if ids and self.origen.get() not in ids:
            self.origen.set(ids[0])
        if len(ids) > 1 and self.destino.get() not in ids:
            self.destino.set(ids[1])
        elif len(ids) == 1:
            self.destino.set(ids[0])

    def _calcular(self):
        if not self.origen.get() or not self.destino.get():
            return
        self.on_route(self.origen.get(), self.destino.get())

    def mostrar_resultado(self, texto):
        self.resultado.config(text=texto)
