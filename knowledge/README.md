# Knowledge Folder Guide

This folder contains the cleaned and GPT-friendly knowledge base for the ADI ecology assistant.

## What is here

- `document_structure_analysis.md` - structure guidance for ecological chapter writing.
- `flora_status.json` - flora conservation status data.
- `fauna_status.json` - fauna conservation status data.
- `redlist_plants_clean.csv` - cleaned plant red list table.
- `deshe_surveys_geo.geojson` - survey polygons and metadata.
- `inpa_ecological_corridors.geojson` - ecological corridor layer.
- `rivers_tama1.geojson` - river layer.
- `rivers_influence_tama1.geojson` - river influence area layer.
- `rtg_corridors_2024.geojson` - RTG corridor layer.
- `tama26_*` files - Tama 26 corridor, bottleneck, and protected-area layers.
- `deshe_survey_lookup.py` - helper logic for ranking relevant DESHE surveys.
- `inpa_lookup.py` - helper logic for reserve, park, and corridor proximity checks.

## Upload priority for GPT Knowledge

If you want a small but useful upload set, start with:

1. `README.md`
2. `document_structure_analysis.md`
3. `flora_status.json`
4. `fauna_status.json`
5. `redlist_plants_clean.csv`
6. `deshe_surveys_geo.geojson`
7. `inpa_ecological_corridors.geojson`
8. `rivers_tama1.geojson`

## Usage guidance

- Use the `.md`, `.json`, `.csv`, and `.geojson` files as primary reference material.
- Treat the `.py` files as helper logic and documentation of how spatial lookups should be reasoned about.
- Prefer this folder over the raw source files in the repository root when building GPT knowledge.
