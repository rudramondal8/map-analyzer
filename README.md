# Dynamic Map Analyzer

A Python route-finding project that models a road network, computes routes, simulates changing traffic, and visualizes the trip on a live map.

## Features

- Finds a route through a directed road graph with a queue-optimized Bellman–Ford implementation.
- Updates road costs as traffic changes and recalculates a route when conditions make it worthwhile.
- Lets you select start and destination points on a map or search named places.
- Displays traffic and route progress, and saves an interactive Folium map.

## Project files

- `map_analyzer3.py` — route-finding and live traffic simulation.
- `nodes.csv`, `edges.csv`, `places.csv` — ready-to-use road graph and place datasets.
- `trip1.html` — sample interactive route visualization.
- `large_dataset.py`, `make_dataset.py`, `make_places.py` — utilities for preparing datasets from an OpenStreetMap XML extract.
- `docs/` — project report and presentation.

The original `map.osm` extract is not included because it exceeds GitHub's 100 MB per-file limit. The prepared CSV datasets are included, so the main program can run without that extract.

## Run

Use Python 3. Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the analyzer from the repository root:

```powershell
python map_analyzer3.py
```

The program opens an interactive plot for selecting map points and showing the changing route. It also writes `tripN.html` map output and, while the plot window remains open, a `tripN.png` snapshot.

The sample `trip1.html` uses Leaflet and OpenStreetMap tiles from external services, so viewing the map requires an internet connection.

## Rebuild datasets

Place an OpenStreetMap XML extract named `map.osm` in the repository root, then run:

```powershell
python large_dataset.py
```

This writes `nodes.csv`, `edges.csv`, and `places.csv`. The alternative `make_dataset.py` uses OSMnx to build the graph, and `make_places.py` extracts named places.
