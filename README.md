# FES_Projecte - Simulador de xarxes

Aplicacio Python per crear i visualitzar una topologia de xarxa dirigida,
calcular rutes de cost minim amb Dijkstra i guardar/carregar xarxes en JSON.

## Requisits
- Python 3.10 o superior
- Tkinter (normalment inclos amb Python)
- No necessita paquets externs

## Executar
Des de la carpeta del projecte:

```bash
python main.py
```

## Provar l'algorisme
```bash
python -m unittest test_dijkstra.py
```

## Funcionalitats
- Afegir i eliminar nodes.
- Afegir i eliminar connexions dirigides amb cost no negatiu.
- Calcular el cami de cost minim entre origen i destinacio.
- Visualitzar la topologia i destacar la ruta calculada.
- Guardar i carregar una xarxa en format JSON.

## Estructura
- `node.py`: classe Node.
- `connection.py`: classe Connection.
- `network.py`: gestio de la xarxa.
- `dijkstra.py`: algorisme de cami minim.
- `validators.py`: validacio de dades.
- `graph_layout.py`: distribucio visual dels nodes.
- `graph_renderer.py`: dibuix de la xarxa.
- `dialogs.py`: finestres per demanar dades.
- `file_manager.py`: guardar/carregar JSON.
- `toolbar.py`: barra d'eines.
- `sidebar.py`: seleccio d'origen/destinacio i resultats.
- `styles.py`: constants visuals.
- `main_window.py`: finestra principal i coordinacio.
- `main.py`: punt d'entrada.
- `test_dijkstra.py`: proves de l'algorisme.

## Nota
Les connexions son dirigides: A -> B no implica B -> A.
Per crear una xarxa bidireccional, afegeix les dues connexions.
