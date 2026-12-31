---
name: group17-report-audit
description: Compare Group 17 clustering notebook changes with this project's LaTeX report and refresh its checklist for figures, methods, results and recommendations.
---

# Group 17 report audit

Work from this repository. Default to `notebooks/Group17_Clustering.ipynb` and `report/main.tex` unless the user names another source. Write the checklist to `report/NOTEBOOK_REPORT_CHECKLIST.md`. Preserve the team's notes and completed items that still apply. Leave notebook execution, the TeX files and the existing figures to the user unless they request further edits.

## Check the evidence

1. Compare the working notebook with `git show HEAD:<path>` or the user's baseline. Include staged and unstaged changes. Match cells by ID or by heading and code when cells move. Compare code, Markdown, execution order, errors, tables and saved graphs separately. Give the revision and use section names plus zero-based cell positions. Avoid assigning authorship from a diff.
2. Follow active LaTeX inputs recursively from main.tex. Ignore commented commands. Inventory figure references, labels, captions, underlying assets, alternate formats, manifests and export scripts. Check the source notebook for each exporter. Different PNG hashes establish different bytes, while the chart content determines whether a refresh is needed.
3. Distinguish recent edits from older report gaps. Check eligibility, features, imputation, transforms, model choices, validation, consolidation, profiles and recommendations. Use saved results from the selected notebook. Flag stale or missing results, and resolve differences between chart captions and plotting code using the code as evidence.

## Write the checklist

- Lead with corrections by active TeX file and location. Separate styling from changes to the analysis. Record which preparation decisions already match.
- Give every plot a source cell, output number, chapter, caption cue and action. Distinguish refresh, add, keep, omit and optional appendix material. List unused assets separately. Check figure references in the compiled PDF if available and flag any mismatch with the source.
- Keep perspective scores separate from final business labels. Verify the rule mapping, counts and totals after reruns because numeric cluster IDs may change. Identify unsupported statements, including sensitivity claims based only on preparing another matrix.
- Check the summary, recommendations, limitations and appendix against the same population. Finish with the steps to refresh figures, check references and review the built PDF. Ask before changing the source notebook or report if the request covers only an audit.
