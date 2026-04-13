# ADI Ecology GPT Knowledge Repo

This repository stores source materials and machine-readable knowledge files for an ecology-focused Custom GPT.

## Repository layout

- `knowledge/` - curated files that are easiest for a GPT to use directly (`.md`, `.json`, `.csv`, `.geojson`, helper `.py` files).
- `layer_data/` - raw GIS layer archives (`.zip`) kept as source material.
- Root-level files - original project documents and exported datasets.

## Best way to use this with a Custom GPT

A GitHub repository alone is not the same as a GPT knowledge base.

You currently have two practical options:

1. Upload selected files from this repo into the GPT's `Knowledge` section.
2. Connect GitHub to ChatGPT as an app, then let ChatGPT read the repository live.

If you want the GPT to have stable, predictable reference material, use uploaded knowledge files.
If you want live repository access, use the GitHub app or build a custom MCP app.

## Recommended files for GPT Knowledge

Start with the `knowledge/` folder, especially:

- `knowledge/README.md`
- `knowledge/document_structure_analysis.md`
- `knowledge/flora_status.json`
- `knowledge/fauna_status.json`
- `knowledge/redlist_plants_clean.csv`
- `knowledge/deshe_surveys_geo.geojson`
- `knowledge/inpa_ecological_corridors.geojson`
- `knowledge/rivers_tama1.geojson`
- `knowledge/rtg_corridors_2024.geojson`

These are more GPT-friendly than the raw `.xlsx`, `.docx`, and zipped GIS layers.

## Notes

- Prefer text-forward files when uploading to GPT Knowledge.
- Keep instructions and behavior rules in the GPT instructions, not in uploaded files.
- Enable `Code Interpreter & Data Analysis` for better handling of CSV, JSON, and spatial data files.

See `GPT_SETUP.md` for the exact setup flow.
