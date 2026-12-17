import tkinter as tk
from tkinter import simpledialog, messagebox


def pedir_nodo(parent, titulo="Añadir nodo"):
    valor = simpledialog.askstring(titulo, "Identificador del nodo:", parent=parent)
    if valor is None:
        return None
    valor = valor.strip()
    if not valor:
        messagebox.showwarning("Dato incorrecto", "El identificador no puede estar vacio.")
        return None
    return valor


def pedir_conexion(parent, network):
    ids = list(network.nodos.keys())
    if len(ids) < 2:
        messagebox.showwarning("Faltan nodos", "Crea al menos dos nodos.")
        return None

    inicio = simpledialog.askstring(
        "Nueva conexion", "Nodo de origen (" + ", ".join(ids) + "):", parent=parent
    )
    if inicio is None:
        return None
    final = simpledialog.askstring(
        "Nueva conexion", "Nodo de destino (" + ", ".join(ids) + "):", parent=parent
    )
    if final is None:
        return None
    peso = simpledialog.askfloat(
        "Nueva conexion", "Coste (numero >= 0):", parent=parent, minvalue=0
    )
    if peso is None:
        return None
    return inicio.strip(), final.strip(), peso
