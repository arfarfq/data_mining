# Group 17 notebook to report checklist

## Report edits after the service flag change

- [ ] **[Cleaning](Chapters/cleaning.tex), lines 28, 35 and 68, and [appendix](Chapters/appendix.tex), lines 95–112.** Split the 255 flagged members into the two cases below. Explain that the old rule flagged both cases for review. The new rule also excludes members who have recorded usage for a service marked “no”. Keep the audit based on the original quantities, before masking and imputation.
- [ ] **[Preprocessing](Chapters/preprocessing.tex), lines 5, 7 and 72.** Change both model populations to 15,393. Check that cell 17 reports 3,336 members (21.7%) with at least one imputed input, replacing 3,351. Recalculate the missing-input table in cleaning and the medians in preprocessing.
- [ ] **[Executive summary](Chapters/Absctract.tex), line 3, and [Results](Chapters/Results.tex), lines 1–11.** Wait for the new segment table in cell 72 before quoting member or revenue shares. The PDF still uses 15,448 members and three groups. See §2 below for the older gaps.

### How to check the counts

**Use 15,393 members for both perspectives.** The counts below come from the current input file. The previous run used 15,448. The decision follows the group's data quality policy. A service flag of “no” conflicts with a positive or negative recorded quantity. We can't tell which field is correct, so we exclude the member once and keep the original record and reason in the audit.

| Stage | Members or rows | Where to check |
|---|---:|---|
| Source rows | 15,465 | Section 2 |
| Exact duplicate rows removed | 15 | Section 2 |
| Distinct members before exclusions | 15,450 | Sections 2 and 4 |
| More than three missing inputs | 2 | Section 6 |
| False service flag and nonzero quantity | 55 | Sections 4 and 6 |
| Members failing both rules | 0 | Section 6 |
| Total distinct exclusions | 57 | Section 8 |
| Eligible members | 15,393 | Both perspectives and final profiles |

- [ ] **Check the service counts in cells 9 and 13.** All 55 exclusions have positive meeting-room hours and a false flag. No false flags accompany negative use in this file. Keep the 200 true flags with zero usage for review (7 meeting rooms, 71 event space, 124 guest passes, with overlap). Check each member once across all services. Use 15,450 for audits before eligibility and 15,393 for model tables. Report the two sparse cases separately.
- [ ] **Missingness and preprocessing.** Refresh the input coverage, medians, masked imputation results and capping tables after the run. The eligibility check found 3,336 members with at least one fill. Use the medians and missingness among the retained customers only. Keep the existing five logged inputs and StandardScaler.
- [ ] **Results and validation.** Refresh the model scores, cluster sizes, stability, combination counts, association tests, residuals and seven profiles. Verify the profile names after K-means renumbers clusters. Sum all seven counts to 15,393 and check that S1 and S4 still capture service users. Explain the exclusion as a data quality decision. The new rule checks for inconsistent records regardless of its effect on silhouette.
- [ ] **Figures and recommendations.** Refresh the 16 figures in the inventory below after a fresh run. Check the segment map and profile labels before export. Update the executive summary, recorded revenue shares, recommendations, limitations and conclusion using the same eligible members.

**Historical reference.** The results, recommendations and segment table below describe the previous run with 15,448 members. Use them to locate old claims. Replace the numbers with the complete rerun before submitting the report.

**First fix the three-group summary.** The current notebook combines seven Behaviour clusters and three Value clusters into seven business segments. The summary and recommendations still use three older groups. Reusing the old counts would change who the report says should receive each offer.

Source: [Group17_Clustering.ipynb](../notebooks/Group17_Clustering.ipynb), compared with commit `26081e8` on main. Cell numbers count from zero, including Markdown. Use the section names if positions move.

## 1. What changed in this round

### Eligibility and segment assignments

- [x] **§1, cell 1.** Only the service-flag row changed in the decision table. Read the sparse profile row alongside §6, which gives both exclusion rules.
- [x] **§§4, 6 and 8, cells 9, 13 and 17.** Cell 9 checks each original service quantity. Cell 13 combines both reasons for exclusion before calculating the medians. Cell 17 checks the retained IDs and the audit. The six inputs, median fill, five log transforms and StandardScaler still apply.
- [ ] **§14, cell 42 and §15, cell 68.** Check the profile mapping before interpreting the rule table. Cell 42 matches service groups by median meeting hours, event hours and guest passes. Weekly visits distinguish the two workspace groups. Median revenue identifies the zero group and renewals distinguish the other two Value groups. If these checks fail, inspect the profiles before naming segments. Cell 68 checks that each eligible ID receives exactly one segment.
- [ ] **Saved outputs.** Restart and run all cells. The saved execution counts jump from 12 to 43 and 46, then back to 15. Cell 13 still shows 255 conflicts retained. Cell 17 still shows 15,448 eligible members. Relative to `26081e8`, saved outputs changed in cells 2, 9, 21, 24, 30 and 35. All 16 chart images match that commit. There are no saved errors. Cell 85 is empty. The scaler comparison has no saved result here, so check the evidence before claiming either scaler worked better.

### Chart styling from commit `26081e8`

- [ ] **Refresh the figures after a clean run.** The notebook uses Arial with DejaVu Sans as backup, bold titles, white backgrounds, green, black and yellow, and a fixed color for each of S1–S7. Keep segment IDs visible in print. Green and yellow compare members and revenue on the share charts. The plan chart colors describe plans. Segment row labels carry the segment colors. Signed heatmaps use black through white to green, with white at zero. Counts and percentages use white to green.
- [ ] **Check the model curves and Ward trees** (cell 26, §11). The model lines use the new colors and distinct markers. The saved source has no extra line transparency. Both exact Ward trees use black branches and show the last 20 branches. Those 20 branches are a display setting. The final assignments come from K-means++.
- [ ] **Refresh the silhouette bands** (cell 28, §11.1). The solid black line marks zero, dashed black marks the sample mean, dashed red marks the class reference of 0.7, and faint vertical guides help read the score. The class reference is a visual aid. It played no role in fitting the clusters.
- [ ] **Correct the caption before exporting.** Cell 27 still says 3–6 for both panels. Cells 28 and 30 use Behaviour **2, 5, 6, 7** and Value **3, 5, 6, 8**. Those are the candidates shown. The full search still covers 2–8. Both saved band plots already show the red reference line. Check both legends after the next run.
- [ ] **Check the left edge of the silhouette plots.** Cell 28 starts the axis at −0.25. Check the lowest sampled score for each panel before export. Extend the axis if any scores fall below that value so readers can see the full negative bars. The counts in parentheses cover all members, while the bars show the sample.

## 2. Report corrections by chapter

These gaps predate the service exclusion. The scores and shares below are from the old run. Use the new results for the report. The current report PDF shows the old executive summary and a single numbered analysis figure. Most results sections still contain headings.

- [ ] **[Executive summary](Chapters/Absctract.tex), lines 3–11.** Replace the old 1,821 / 10,693 / 2,934 split and 59.3% revenue headline. Before the exclusion, S1 contained 1,753 members (11.35%) and accounted for 45.76% of recorded revenue. The old 1,821-member group corresponds in size to S7. Its median revenue is zero, while 1,742 members have an observed zero. Remove the claim about three resamples and the claim that alternate scaling or capping changed final assignments unless supported by a separate rerun. Review the draft marker and brackets with the group before submission.
- [ ] **[Introduction](Chapters/Introduction.tex) and [cleaning](Chapters/cleaning.tex), especially lines 26–28, 35 and 68.** Use the new eligibility counts above. Check the audit and missing-input tables against Sections 4, 6 and 8. Keep confirmed zero quantities. Check the capping reference against the transformation section.
- [ ] **[Preprocessing](Chapters/preprocessing.tex), lines 5–24 and 27–42.** Keep four Behaviour inputs (weekly visits, meeting hours, event hours and guest passes) and two Value inputs (lifetime revenue and renewals). The baseline fills missing values with feature medians. Recalculate the number of members with missing Value inputs and the masked median versus KNN error table using the new population. Update the comments on errors after checking the new values.
- [ ] **Preprocessing, lines 46–72 and [appendix](Chapters/appendix.tex), extreme positives.** Cell 15 uses log(1+x) on all four Behaviour features and revenue. Renewals stay in their original units before standardisation. StandardScaler uses each feature's mean and standard deviation. The alternative caps the same five features in their original units at their individual 99th percentiles before scaling. Log and cap are separate treatments. Only the log baseline feeds the fitted perspective models. The diagnostic Spearman heatmap uses observed pairs and rank correlations. The approach already used Spearman before the color edits.
- [ ] **[Theory](Chapters/Theory.tex), lines 3–55 and 117–121.** Explain Ward, random K-means and K-means++ initialization. In §10 the code fits each perspective separately for k = 2–8. Exact Euclidean Ward uses a tree for each perspective. Both K-means variants use 20 starts and seed 42. Add a plain definition of silhouette, SSE, explained variation and stability. Resolve the Ward figure placeholder and incomplete citation. The methodology input is commented out in main.tex, so place the actual procedure in an active chapter.
- [ ] **[Results](Chapters/Results.tex), lines 1–3.** Add a model selection table from cells 24, 30, 32 and 37. The same 2,000 sampled members supply the silhouette scores. SSE and explained variation use all eligible members. Behaviour K-means++ at seven gives silhouette 0.5070 and R² 0.8002. Value at three gives 0.5655 and 0.7027. Explain that Behaviour at two scores 0.5370 but captures much less variation. Value at eight scores 0.5736 but adds complexity. Explain the selected counts using profiles and sizes too.
- [ ] **Results, integration heading, line 5.** Check the counts for all 21 possible combinations in the 7 × 3 table (cell 62). Cell 68 groups the five service patterns together, keeps regular and occasional workspace use separate, and applies these three categories to two financial groups. All near-zero Value members go to S7. This gives 3 × 2 + 1 = 7. Ward contributes to model comparison only. Check the IDs after cell 42 matches the profiles. Verify that the row and column totals in cell 62 agree with the two sets of cluster sizes.
- [ ] **Results, final customer profiles, line 7.** Use cells 72, 76, 82 and 84 for segment size, observed financial coverage, usage, standardized means, external fields and plan mix. The revenue denominator is total recorded lifetime revenue among eligible members. Use raw observed units for customer descriptions. The plan chart excludes missing and unknown plans.
- [ ] **Results, validation, lines 9–11.** Cells 35–39 use 20 samples of 80% without replacement, refitting preprocessing and the selected K-means++ models. Mean adjusted Rand index (agreement with the full fit) is 0.9955 for Behaviour and 0.9995 for Value. These measure the separate models. The notebook ends in §16.5 and has no saved silhouette plot for the seven combined labels in this copy. Report final separation only with a matched, reproducible calculation. Cells 78–81 give chi-square 863.7333, 12 degrees of freedom, Cramér's V 0.1672 and Bonferroni-adjusted residuals across 21 cells. The association is weak despite the small p-value. This test measures the relationship between the two perspectives.
- [ ] **[Recommendations](Chapters/Recommendations.tex), lines 3–9.** Replace the three old segment headings or explicitly map any shared actions to S1–S7. Use the profiles to explain why an action fits each group. Check billing for near-zero records before targeting. Separate pilot ideas from observed outcomes.
- [ ] **[Limitations](Chapters/Limitations.tex) and [conclusion](Chapters/Conclusion.tex).** Cover overlap from grouping different services, missing revenue, sensitivity to the rule mapping and the limits of perspective stability. Use seven labels and the same eligible population throughout. Check the final PDF for visible placeholders and unresolved references.

### Previous seven-segment table (15,448 members)

Use §15.6, cell 72. Revenue is the share of recorded lifetime revenue. Rounded percentages can differ from 100% by a few hundredths.

| ID | Segment | Members | Member share | Revenue share |
|---|---|---:|---:|---:|
| S1 | High-Value Service Users | 1,753 | 11.35% | 45.76% |
| S2 | High-Value Regular Users | 1,104 | 7.15% | 8.10% |
| S3 | High-Value Occasional Users | 978 | 6.33% | 10.72% |
| S4 | Service Users with Limited Renewals | 2,255 | 14.60% | 22.21% |
| S5 | Regular Workspace Users | 3,246 | 21.01% | 6.84% |
| S6 | Occasional Workspace Users | 4,291 | 27.78% | 6.36% |
| S7 | Near-Zero Recorded Value | 1,821 | 11.79% | 0.00% |

## 3. Figure checklist

The compiled PDF and `Chapters/preprocessing.tex:48–50` agree on Figure 1, labelled `fig:preparation-distributions`. The current plot applies log(1+x) to observed values on a linear axis. Make that clear in the caption. All 16 saved notebook PNGs differ in file bytes from the existing report PNGs. Check the rendered content when refreshing. The names below are proposed targets in `Graphics/analysis/` except for the first row, which uses the existing reference. Each source gives the zero-based cell and the one-based output position, including tables and text. Check positions after rerunning.

| Done | Source | Action and target | Destination and caption details |
|---|---|---|---|
| [ ] | 19.2 | Refresh `clustering_input_distributions.png` | Preprocessing, existing Figure 1. Six observed inputs after applying log(1+x). Renewals are logged here for display only. Keep the existing label. |
| [ ] | 19.3 | Add `spearman_inputs.png` | Preprocessing or appendix. Spearman correlations on available pairs before imputation. |
| [ ] | 26.1 | Refresh `notebook_model_curves.png` and add | Results, model selection. Show SSE, R² and sampled silhouette by method and perspective for k = 2–8. |
| [ ] | 26.2 | Refresh `notebook_full_ward_trees.png` and add | Theory or appendix. Two black Ward trees, last 20 branches. Explain the heights. These trees do not assign the selected K-means labels. |
| [ ] | 28.1 | Add `silhouette_behaviour.png` | Results or appendix. Behaviour K-means++ at 2, 5, 6, 7. Use the new legend. |
| [ ] | 28.2 | Add `silhouette_value.png` | Same location. Value K-means++ at 3, 5, 6, 8. Bands show sampled members, counts in parentheses refer to all fitted members. |
| [ ] | 39.1 | Add `perspective_stability.png` | Validation. Twenty ARI scores per perspective. |
| [ ] | 45.1 | Add `perspective_sizes.png` | Results or appendix. Seven Behaviour sizes and three Value sizes, counts and percentages. |
| [ ] | 50.1 | Add `perspective_profiles.png` | Results. Mean standardized features for each perspective, with zero at the overall mean. |
| [ ] | 57.1 | Optional `perspective_revenue.png` | Appendix. Member and recorded revenue shares within each perspective. |
| [ ] | 63.1 | Refresh `notebook_cross_counts.png` and add | Integration. Counts and percentages within each Behaviour row. |
| [ ] | 70.1 | Add `segment_rules.png` | Integration. Show how each of the 21 cells maps to S1–S7. Prioritize this if space is tight. |
| [ ] | 74.1 | Add `segment_revenue.png` | Final customer profiles. Compare member share and revenue share for S1–S7. |
| [ ] | 76.1 | Refresh `notebook_profiles.png` and add | Final customer profiles. Seven rows and six features. Keep the divider between the two perspectives. |
| [ ] | 81.1 | Add `adjusted_residuals.png` | Validation or appendix. Stars mark combinations above the adjusted absolute cutoff of 3.038. |
| [ ] | 84.3 | Add `segment_plans.png` | Customer profiles or appendix. Percentage among known plans within each segment. |

### Figures to leave out or replace

- [ ] The active LaTeX chapters have no obsolete clustering figure to remove. The following files are stored assets. Keep them out of the report unless their source is verified. Preserve the files for the team.
- [ ] Replace the old single `notebook_silhouette_bands.png` with the two perspective panels above. Use one model comparison layout and one segment profile layout. Check `model_comparison` and `final_profiles` (PNG/PDF) against the current run before reuse.
- [ ] Omit `merge_dendrogram.png` and `integrated_sensitivity` (PDF/PNG) from the current solution. The business merge uses explicit rules. The current notebook only prepares an alternative capped matrix.
- [ ] Check `notebook_context.png` and `notebook_distributions.png` for older segment definitions. Prefer the current plan chart and the seven-row profile table. Keep one distribution figure in the main text. The other distribution copies (`observed_distributions`, `preparation_distributions`) and separate preparation missingness/imputation figures can stay unused if the tables already cover them.

## 4. Before sending the report

1. [ ] Run the notebook from a fresh kernel. Confirm 15,393 assignments, the profile names for each numeric ID, and the seven counts. Verify the zero and mean lines, the 0.7 guide, the grid, both Ward plots and the S1–S7 colors at report size.
2. [ ] Save the notebook and export the selected figures. Both `report/export_figures.py` and `report/export_preprocessing_figures.py` still read `Group17_Clustering_Code.ipynb`. Check their cell selectors, filenames and input CSVs before switching sources. The preparation script writes `preparation_distributions.png`, while the active TeX uses `clustering_input_distributions.png`. Both `figure_manifest.json` and `preparation_manifest.json` point to the older notebook. Update them and the report README after export.
3. [ ] Add figure references and captions to the active chapters. Build from `report/` with `make`. Check that Figure 1 still resolves through `fig:preparation-distributions`. Check the PDF for broken links, clipped labels, readable panels and agreement between the summary, figures, tables and recommendations.
