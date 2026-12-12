# UnlimitedBD Network Topology UI

Created and owned by Shoukhin.

Generate a portable standalone HTML network topology viewer with interactive node filtering and SVG connection visualization.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Generate an HTML file at a new path and open it in a modern browser. The viewer is self-contained and makes no network requests.

```sh
python tool.py example.json --output topology.html
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: JSON graph with unique symbolic nodes, labels and undirected links; operator-selected HTML output path.

Output: Self-contained local HTML with SVG topology and client-side node filter.

Limitations: No live discovery, network scans, remote services or topology claims. Layout is circular, intended for up to 100 nodes. Use sanitized inventories; output includes supplied labels.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#NetworkTopology #Visualization #Networking #Svg #WebUi #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
