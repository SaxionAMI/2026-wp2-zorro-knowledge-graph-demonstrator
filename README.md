# ZORRO WP2 knowledge graph demonstrator

Static website that demonstrates ZORRO work-package results on the Fischertechnik
training factory: ontology viewer, knowledge graph explorer, SPARQL queries, query
builder, factory components and the Capella model.

Everything lives in [`demonstrator/`](demonstrator/):

- [USAGE.md](demonstrator/USAGE.md): run the site and what each tool does
- [ADDING_PAGES.md](demonstrator/ADDING_PAGES.md): add your own page
- [STRUCTURE.md](demonstrator/STRUCTURE.md): folder layout

## Quick start

```sh
python3 demonstrator/serve.py
```

Open <http://localhost:8000/demonstrator/>. Add `?pi=true` for the touchscreen mode.

## Data and tests

```sh
pip install -e ".[dev]"
python3 demonstrator/build_data.py     # after changing files in demonstrator/data/source/
pytest
```

## Origin

This repository started as a fork of [kai-vu/zorro](https://github.com/kai-vu/zorro)
(aircraft maintenance knowledge graph proof-of-concept). That research code has been
removed here; see the original repository for it.
