# CAD Models

CAD Models is a searchable catalogue of CAD parts, assemblies, and reference
drawings. Each entry describes the model and links to available CAD files, preview
images, and technical companions.

The catalogue includes reusable CAD models and assembly references. Each
entry shows the files currently available for download.

**[Search the catalogue](https://leomrocha.github.io/cad-models/)**
· [Browse subjects](https://leomrocha.github.io/cad-models/browse.html)
· [User guide](https://leomrocha.github.io/cad-models/manual.html)
· [Agent guide](https://leomrocha.github.io/cad-models/agents.html)

## Find and download a model

1. Search by name, part number, standard designation, or keyword. Try
   `LS-PS310K` or `ISO 4017`.
2. Select **SQLite** or **DuckDB with Parquet**. Both search the same catalogue.
   Use a filter to narrow results, or browse by subject.
3. Open a result to inspect its geometry scope and available files.
   Download the CAD file and read its companion when listed. Entries can
   describe a model even when a CAD download is unavailable.

## Contribute

[Open an issue](https://github.com/leomrocha/cad-models/issues/new) to report a
broken download, correct a model record, suggest a search improvement, or
propose a model or subject. Include the affected entry or search query and any
supporting evidence. See the [contribution guide](CONTRIBUTING.md) for model
sources, redistribution, preview images, and proposed changes.

## Generate a standard component

The headless Sculta generator accepts a reviewed size dataset and the
parameters for the requested component. It writes one IFC and prints a
JSON receipt with the resolved dimensions and free-space checks. Use the
[example recipes](data/component-recipes/README.md) to generate a component
from a fresh checkout. The [implementation plan](STANDARD-COMPONENTS-PLAN.md)
records the other component families, dimensional sources and geometry checks.
The [standard component models](data/packages/models/standard-components/)
include an IFC and a companion with the generation command for each family.
Existing catalogue records with a generated IFC list it alongside their original CAD download.

## Search from an agent or script

Run these commands from the repository root. SQLite uses Python's standard
library and searches the database already included in the checkout.

```sh
python scripts/search.py --data data 'LS-PS310K'
python scripts/search.py --data data --filter tags caster --limit 10
python scripts/search.py --data data --filter tags standard-component --limit 300
```

For DuckDB, use an interpreter with the dependencies from `requirements.txt`
and pass `--engine duckdb`. Both engines return JSON. The
[catalogue search skill](skills/cad-catalogue-search/SKILL.md) covers how to
interpret results and share findings.

## Build and maintain the site

Each model folder under `data/packages/models/` contains the CAD file, its
Markdown companion, and its images and thumbnail. Model pages and search cards
link directly to the tracked files on `raw.githubusercontent.com`.

See the [preview workflow](https://leomrocha.github.io/cad-models/preview-workflow.html)
for model images and search thumbnails.

The Jekyll site source is in `docs/`.
Build and preview the site locally with Jekyll and Node.js.

```sh
jekyll build --safe --source docs --destination _site
CATALOGUE_ROOT=_site node scripts/serve.mjs
```

Open <http://127.0.0.1:8339>. Edit the user-facing Markdown in `docs/`.
The site links to the repository contribution guide.

For changes to catalogue records, refresh the generated indexes and model routes
from the repository root, then run the Jekyll build again.

```sh
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build.py
python scripts/sync-docs.py
```

The model metadata starts in `data/pilot.json`. The sync command updates
the Jekyll model routes. The catalogue JSON, SQLite, and Parquet files live in
`data/`. The browser loads them directly from the repository.
