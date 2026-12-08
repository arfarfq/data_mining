# ACDC Deliverable 2 report

Cleaning and preprocessing contain a framework of bullets, evidence tables and graphs
from `notebooks/Group17_Clustering_Code.ipynb`, Sections 1--9. Items labelled
"To expand" or "To verify" identify follow-up work. Other report sections remain
headings-only placeholders.

Compile with `make` from this directory. The deliverable is
`Group17_Clustering_Report.pdf`; intermediate files go in `build/`.

Reproduce the preparation graphs with
`../.venv/bin/python export_preprocessing_figures.py`. This replays preparation only,
extracts the saved distribution plot and reads the saved imputation comparison;
it does not fit clustering models. Figure sources and the notebook hash are in
`Graphics/analysis/preparation_manifest.json`.
