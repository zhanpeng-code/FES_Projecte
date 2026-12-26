
import json

from network import Network


def guardar_red(network, ruta):
    """Guarda una red en formato JSON."""

    datos = {
        "nodes": [
            nodo.to_dict()
            for nodo in network.nodos.values()
        ],
        "connections": [
            conexion.to_dict()
            for conexion in network.conexiones
        ],
    }

    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(
            datos,
            archivo,
            ensure_ascii=False,
            indent=4,
            allow_nan=False
        )


def cargar_red(ruta):
    """Carga una red desde un archivo JSON."""

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

    except json.JSONDecodeError as error:
        raise ValueError("El archivo JSON no tiene un formato valido.") from error

    if not isinstance(datos, dict):
        raise ValueError("El contenido JSON debe ser un objeto.")

    nodos = datos.get("nodes", [])
    conexiones = datos.get("connections", [])

    if not isinstance(nodos, list) or not isinstance(conexiones, list):
        raise ValueError("Los nodos y conexiones deben ser listas.")

    nueva_red = Network()

    try:
        for item in nodos:
            if not isinstance(item, dict):
                raise ValueError("Los datos de un nodo no son validos.")

            nueva_red.agregar_nodo(
                item["id"],
                item.get("x", 0),
                item.get("y", 0)
            )

        for item in conexiones:
            if not isinstance(item, dict):
                raise ValueError("Los datos de una conexion no son validos.")

            nueva_red.agregar_conexion(
                item["start"],
                item["end"],
                item["weight"]
            )

    except KeyError as error:
        raise ValueError(
            f"Falta un campo obligatorio en el archivo: {error}"
        ) from error

    return nueva_red
