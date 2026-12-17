import json
from network import Network


def guardar_red(network, ruta):
    datos = {
        "nodes": [n.to_dict() for n in network.nodos.values()],
        "connections": [c.to_dict() for c in network.conexiones],
    }
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


def cargar_red(ruta):
    with open(ruta, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    nueva_red = Network()
    for item in datos.get("nodes", []):
        nueva_red.agregar_nodo(item["id"], item.get("x", 0), item.get("y", 0))
    for item in datos.get("connections", []):
        nueva_red.agregar_conexion(
            item["start"], item["end"], item["weight"]
        )
    return nueva_red
