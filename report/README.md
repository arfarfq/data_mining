# ACDC Deliverable 2 report

All 43 Markdown cells from `notebooks/Group17_Clustering.ipynb` are copied into
the report chapters with their original wording, spelling and notebook headings.
Only Markdown formatting is translated into LaTeX. The text is grouped into
introduction, cleaning, preprocessing, experimental design, model selection,
profiles, integration and validation (including stability).

Exact Markdown copies are in `Markdown/`; `Markdown/cells.json` maps each file
to the original zero-based notebook cell indices. Relevant saved aggregate tables, plots and short result summaries are included
beside the Markdown that introduces them. Sample member previews, runtime details
and progress logs are omitted; notebook code is not included. Other existing report content remains in place.

Compile with `make` from this directory. The deliverable is
`Group17_Clustering_Report.pdf`; intermediate files go in `build/`.

Reproduce the preparation graphs with
`../.venv/bin/python export_preprocessing_figures.py`. This replays preparation only,
extracts the saved distribution plot and reads the saved imputation comparison;
it does not fit clustering models. Figure sources and the notebook hash are in
`Graphics/analysis/preparation_manifest.json`.

Refresh the saved outputs with `python3 export_notebook_outputs.py`, then run
`make`. This exports only the stored outputs of `Group17_Clustering.ipynb`;
it does not execute notebook cells. Images are copied byte for byte, and table
values retain their saved precision. Wide tables are split into readable blocks.
`NotebookOutputs/manifest.json` records the notebook hash and source cell/output
indices for each included result.

The report retains 20 saved aggregate tables, 11 plots and one source-row summary.
The selection keeps the missing-value and imputation evidence, marginal model-selection
comparisons, stability checks, original-unit cluster profiles, overlap tables,
segment mapping and final profiles. Exhaustive algorithm grids, duplicate views,
peripheral demographic summaries and most console messages are omitted.
The cleaning audit remains available in the existing annex.
