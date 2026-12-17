# FES_Projecte - Simulador visual de xarxes

Aplicació Python per crear i visualizar una topologia de xarxa dirigida, calcular rutes de cost mínim amb Dijkstra i guardar/carregar xarxes en JSON.

## Requisits
- Python 3.10 o superior
- Tkinter
- No necessita paquets externs

## Executar (macOS)
Des de la carpeta del projecte:

```bash
python3 main.py
```

## Ús amb el ratolí
1. Prem **＋ Añadir nodo** i fes clic al llenç per crear un node (A, B, C...).
2. Prem **↖ Seleccionar / mover** i arrossega els nodes per canviar-ne la posició.
3. Prem **↗ Conectar**, fes clic al node d'origen i després al node de destí. Escriu el cost directament al petit camp que apareix al llenç i prem Enter.
4. Fes doble clic en un node per canviar-ne el nom.
5. Prem **⌫ Eliminar** i fes clic en un node o a prop d'una connexió per eliminar-la.
6. Prem **◎ Elegir origen** i fes clic al node inicial; després **◎ Elegir destino** i fes clic al node final.
7. Prem **Calcular ruta** per veure el camí mínim ressaltat i el cost total.
8. Utilitza **Guardar** i **Abrir** per desar/carregar una topologia JSON.

Les connexions són dirigides: A → B no implica B → A. Per crear una xarxa bidireccional, afegeix les dues connexions.

## Provar l'algorisme

```bash
python3 -m unittest test_dijkstra.py -v
```

## Estructura
- `node.py`: classe Node.
- `connection.py`: classe Connection.
- `network.py`: gestió de la xarxa.
- `dijkstra.py`: algorisme de camí mínim.
- `validators.py`: validació de dades.
- `graph_layout.py`: distribució visual dels nodes.
- `graph_renderer.py`: dibuix de la xarxa.
- `file_manager.py`: guardar/carregar JSON.
- `toolbar.py`: barra d'eines.
- `sidebar.py`: origen/destinació i resultats.
- `styles.py`: constants visuals.
- `main_window.py`: interacció del ratolí i coordinació de la finestra.
- `main.py`: punt d'entrada.
- `test_dijkstra.py`: proves de l'algorisme.
