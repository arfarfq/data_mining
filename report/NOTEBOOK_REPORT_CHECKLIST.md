# Group 17 notebook to report checklist

## Final solution and evidence

Use [Group17_Clustering_Code.ipynb](../notebooks/Group17_Clustering_Code.ipynb) as the current source. The previous code notebook is saved as Group17_Clustering_Code_Backup.ipynb. K-means++ supplies seven Behaviour and three Value groups. Ward groups the populated combination averages into eight final segments. Behaviour and Value SOM maps remain supporting comparisons.

The renamed deliverable has the same 110 cell sources, execution counts and saved outputs as the reviewed Group17_Clustering.ipynb at commit 65efc6f. It has 55 code cells and no saved errors. Six nonempty setup cells (helpers, aliases and SOM settings) intentionally have no displayed output. Positions below count cells from zero, including Markdown. Refresh report exports only after replacing their old cell mappings.

- [x] Keep the agreed preparation rule. Only the service-flag row changed in the Section 1 decision table.
- [x] Keep source values and exclusion reasons in the audit. Exclude members whose flag says no while the recorded quantity is positive or negative. Keep yes with zero use for review.
- [x] Keep median imputation, the same six model inputs, five log transforms and StandardScaler. Both perspectives use the same eligible IDs.
- [ ] Verify preparation counts and final model results after the fresh run.
- [ ] Confirm the eight counts and score table. The reorganized core workflow has reproduced the reviewed counts and metrics separately.

| Preparation stage | Expected reviewed count |
|---|---:|
| Source rows | 15,465 |
| Exact duplicates removed | 15 |
| Distinct members assessed | 15,450 |
| Sparse records excluded | 2 |
| False service flag with nonzero use | 55 |
| Members failing both rules | 0 |
| Eligible members | 15,393 |
| Members with at least one imputed model input | 3,336 |
| Retained yes flags with zero usage | 200 members |

## Report corrections by active chapter

- [ ] **[Executive summary](Chapters/Executive_summary.tex).** The latest file contains only its section heading. Write the final summary using the eight Ward profiles and refreshed recorded-revenue shares. Use 15,393 eligible members. Choose the headline after checking refreshed revenue shares.
- [ ] **[Introduction](Chapters/Introduction.tex) and [cleaning](Chapters/cleaning.tex), especially lines 28, 35 and 68.** Replace the statement that all service conflicts were retained. All 55 current exclusions have positive meeting-room hours and a false flag. No false flags accompany negative use in this input file. Keep the 200 true flags with zero use. Use 15,450 for pre-eligibility audits and 15,393 for modelling.
- [ ] **[Preprocessing](Chapters/preprocessing.tex), lines 5–42 and 72.** Refresh medians, coverage and masked Median/KNN errors. Keep four Behaviour and two Value inputs. The baseline uses feature medians and log(1+x) for weekly visits, meeting hours, event hours, guest passes and lifetime revenue, followed by StandardScaler. Renewals remain unlogged for modelling.
- [ ] **Preprocessing, lines 46–72, and [appendix](Chapters/appendix.tex).** Explain the observed log(1+x) histograms, where renewals are logged only for display. The axes show transformed values. The capping alternative uses original-unit 99th percentiles and is separate from the log baseline. Spearman uses observed pairs.
- [ ] **[Methodology](Chapters/methodology.tex), lines 20, 26–58, 62–70 and 84.** Refresh the old model scores, cluster shares and business-rule merge explanation. The curves use Graphics/notebook_outputs/cell_26_0.png and the bands use Graphics/silhouette.png and silhouette_2.png. Current sources are cells 30 and 32. Describe Behaviour candidates 2,5,6,7 and Value candidates 3,5,6,8. Explain Ward integration and the selected eight groups.
- [ ] **Theory material in [methodology](Chapters/methodology.tex).** Theory.tex is not an active input in the latest main.tex. Explain perspective K-means, supporting SOM and Ward integration in the active methodology. Ward uses Euclidean distances between combination averages, giving each populated combination equal weight. Each customer receives their combination's final label. The final Ward step cannot split a combination. Resolve the Ward placeholder and unfinished citation.
- [ ] **[Results](Chapters/Results.tex), model selection.** Keep essential k=2–8 perspective comparisons, the SOM comparison at matching counts and selected K-means 7/3 profiles. K-means is retained as the reviewed input to Ward. Avoid claiming it outperformed every SOM option.
- [ ] **Results, embedded notebook outputs.** Rebuild the remaining NotebookOutputs/cell_70, cell_76, cell_81 and cell_84 inputs in Results.tex. These names refer to earlier notebook positions and old seven-segment results. Update the source mappings and captions for the eight-group workflow. Replace the old 15,448-member provisional-results notice and outdated manually written model-comparison values.
- [ ] **Results, integration.** Show the 7 × 3 combination table, Ward tree and final-count comparison. Two groups have the best silhouette (0.4749) but put 91.8% of customers in one group. Eight has the highest silhouette among k=3–8 (0.3526), explains 57.31% of variation and offers more detailed profiles. This is a practical selection among tested solutions. SSE is 39,430.4557 on the combined prepared space.
- [ ] **Results, validation.** Keep perspective stability separate from final-merge quality. Reviewed perspective ARI means are 0.9964 for Behaviour and 0.9996 for Value. Final Ward stability was not tested. Final silhouette uses up to 2,000 common sampled IDs. C3 has only eight sampled customers, so its negative-score estimate needs care.
- [ ] **Results, perspective association.** Refresh chi-square, Cramér's V and adjusted residuals from Section 19. These describe the two perspective labels, not final Ward quality.
- [ ] **Results, final profiles.** Use original-unit means, medians, ranges, positive-use ranges and observed coverage. Include known plan shares, external fields, team-account flags and recorded revenue shares. The figures and summaries describe eight Ward groups C0–C7.
- [ ] **[Recommendations](Chapters/Recommendations.tex) and Appendix E.** Replace S1–S7 actions, the old approximately 68% revenue priority and the segment-recommendations table with proposals grounded in the eight Ward profiles. C3 and C5 have zero recorded revenue despite active service use. Review billing and linked accounts before commercial targeting. The data do not establish profitability or the revenue effect of an offer.
- [ ] **[Limitations](Chapters/Limitations.tex) and [conclusion](Chapters/Conclusion.tex).** Include the broad 62.3% group, small groups, overlap, sampled-score uncertainty, missing revenue, equal weighting of combination averages and untested final stability.
- [ ] **Appendix.** Refresh cleaning decisions, missingness, coverage and final tables. Replace superseded business rules and S1+S4 experiments.

## Proposed report structure for the updated notebook

Use this order to bring the new preprocessing, SOM results and eight-group Ward solution into the report. Keep one main explanation for each step, and put detailed comparisons in the appendix where they interrupt the main story.

1. **Executive summary.** State the goal, the 15,393-member modelling population, the two perspectives, the eight final Ward groups and the main customer findings. Use refreshed profiles and recorded-revenue shares. Mention that revenue records do not show profitability or prove that an offer will increase revenue.
2. **Introduction and project questions.** Describe the segmentation goal and the questions the analysis answers. Briefly explain why Behaviour and Value are separate views.
3. **Data cleaning and preparation.** Show the count from 15,465 source rows to 15,450 distinct members and then 15,393 eligible members. Explain the two sparse-record exclusions and the 55 false service flags with nonzero use. Describe the six inputs, median imputation, five log transforms, unlogged renewals and StandardScaler. Include missingness, imputation checks and before/after feature distributions.
4. **Methods and model checks.** Explain K-means++ for the seven Behaviour and three Value groups, plus the comparable SOM runs on both views. Define SSE, R² and silhouette in plain language. Report the perspective stability results separately. Show how the two labels form 21 populated combinations and how their relationship was checked.
5. **Choosing the final segments.** Explain that Ward clusters the standardized means of the populated Behaviour–Value combinations, then assigns each customer's combination label back to that customer. Show the k=2–8 comparison. Acknowledge the SSE elbow near four; explain that eight was retained for its richer profiles, highest silhouette among k=3–8 and higher explained variation, while noting its less balanced sizes and sampled silhouette limits.
6. **Results and customer profiles.** First summarize the seven Behaviour and three Value profiles and what SOM maps add. Then present the eight Ward group counts, feature heatmap, PCA/t-SNE/UMAP views using the same sample, and per-group silhouette bands. Describe each final group using original-unit feature values and relevant customer context, plans and recorded-revenue shares.
7. **Recommendations.** Link possible next steps to the eight profiles. Treat zero recorded revenue alongside active service use as a billing or account-linking question to investigate. Present commercial ideas as pilots to measure, not proven revenue improvements.
8. **Limitations and conclusion.** Cover group overlap, the large C0 group, small C3/C5 groups, sampled silhouette estimates, missing revenue, equal weighting of populated combination averages and the lack of final Ward stability testing. Close with what the eight-group solution is useful for and what needs validation.
9. **Appendix.** Put full candidate-score tables, detailed perspective profiles, the 21-combination counts, Ward tree, stability details, extra SOM maps and supporting customer-profile tables here when they are too detailed for the main discussion.

## Final decision after comparing four and eight groups

- [x] Keep eight Ward groups after reviewing the four-versus-eight comparison. Remove the experimental Section 24 and explain the decision in Section 20.1.
- [ ] **Results, model selection.** Acknowledge the SSE elbow around four. Eight has silhouette 0.3526 versus 0.3288 and R² 57.31% versus 41.84%. Four has fewer negative sampled scores (2.9% versus 3.8%). Describe the tradeoff rather than claiming every measure favors eight.
- [ ] **Results and recommendations.** Explain which differences eight preserves. Four combine basic workspace users with 1,643 regular meeting-room users, hiding meeting usage behind a zero combined median. Four also combine active zero-revenue guest-and-meeting users with low-use near-zero-revenue customers, and merge different event-service patterns. Use the retained eight-group profiles to support these statements.
- [ ] **Figures and limitations.** Keep the Section 20.1 selection curves and final eight-group figures. Leave experimental comparison figures out of the report. Retain the large-group, small-group, revenue-recording and untested-stability limitations.

## Decision after the five-versus-eight check

- [x] Keep eight clusters and remove the five-versus-eight experimental section, including its shared-coordinate projections.
- [ ] Use the retained eight-cluster profiles in the report. Five would combine basic workspace users with regular meeting-room users, active zero-revenue guest users with low-use near-zero-revenue customers, and heavy multi-service users with event-and-meeting users. The five-group solution still leaves a 138-customer group.
- [ ] Keep the final score tradeoff clear. Eight has silhouette 0.3526 and R² 0.5731 versus 0.3305 and 0.4321 for five. Five has fewer negative sampled scores, 2.45% versus 3.80%. Eight was retained for useful customer distinctions as well as its higher average silhouette and explained variation.

## Current notebook checks for the report refresh

- [x] Use green and black for two-category share comparisons, and the defined bright palette for clusters and membership plans.
- [x] Keep customer/revenue bars vertical. Show membership-plan bars horizontally, with a percentage inside every nonzero tier portion and C0 at the top.
- [x] Apply gray dashed 25%-opacity guides at value-axis ticks behind bar charts and Section 13.2 boxplots.
- [x] Put imports in the first code cell and functions in commented setup cells. Remove unused imports, constants, helper and write-only caches.
- [x] Fix the statistical distribution/color-scale name collision with normal_distribution. Restore the preprocessing helper's LOG_COLUMNS reference. Verify supported preprocessing configurations.
- [x] Match the numerical Markdown to saved results, including the chi-square value of 860.76, perspective profiles and final Ward scores.
- [x] Keep Sections 17.4 and 17.5 profiles in tables with their existing wording.
- [ ] Refresh report figures and embedded output files using the corrected export mappings.

## Reviewed final group counts

The reorganized core workflow reproduced these counts. Confirm them against the fresh saved run. Cluster numbers identify this fit and the names describe the reviewed profiles.

| Group | Profile | Customers | Share |
|---|---|---:|---:|
| C0 | Basic Workspace Users | 9,592 | 62.31% |
| C1 | Low-Use Members with Near-Zero Recorded Revenue | 1,550 | 10.07% |
| C2 | Guest and Meeting Users | 1,225 | 7.96% |
| C3 | Guest and Meeting Users with Zero Recorded Revenue | 122 | 0.79% |
| C4 | Heavy Multi-Service Users | 461 | 3.00% |
| C5 | Event and Meeting Users with Zero Recorded Revenue | 138 | 0.90% |
| C6 | Regular Meeting-Room Users | 1,643 | 10.67% |
| C7 | Event and Meeting Users | 662 | 4.30% |
| Total | | 15,393 | 100% before rounding |

## Figure checklist after the clean run

- [ ] Refresh bar charts after adding shared gray, dashed, 25%-opacity value-axis gridlines behind the bars. Vertical charts use y-axis guides; the horizontal plan chart uses x-axis guides. The Section 13.2 boxplots follow the same grid style.

- [ ] Keep the Section 22.4 customer/revenue chart vertical. Refresh the membership-plan figure after its horizontal layout change. The plan chart labels each tier's percentage within its cluster among known plans, with C0 at the top. Customer and revenue shares remain green and black.

- [ ] **Category colors after the styling update.** Refresh Section 22.4's revenue and plan figures, perspective size/share charts and the SOM method comparison. Cluster IDs use the shared bright palette. Two-category comparisons use green and black. Customer/member shares are green and recorded revenue shares are black. Perspective comparisons also use green and black. Plan colors come from PLAN_COLORS and the existing shared palette. The five SOM methods use distinct palette entries. Continuous heatmaps and SOM distance/count scales retain their numeric meaning.

The active analysis image is in Chapters/preprocessing.tex, lines 48–50, labelled fig:preparation-distributions. Refresh it from cell 23, output 2 (one-based) of the deliverable notebook. The existing report/Group17_Clustering_Report.pdf was checked with text extraction. It still shows the 15,448-member baseline, provisional results and seven S1–S7 business segments. Rebuild it after edits and review the refreshed figures and references. Sources below give the zero-based code cell and expected one-based output position, including text and tables. Confirm positions after running. Filenames are proposed targets in Graphics/analysis/.

| Done | Source | Action and target | Chapter and caption cue |
|---|---|---|---|
| [ ] | 23.2 | Refresh clustering_input_distributions.png | Preprocessing. Six observed log(1+x) histograms. Keep the active figure label. |
| [ ] | 23.3 | Add spearman_inputs.png | Preprocessing or appendix. Rank correlations on observed pairs. |
| [ ] | 30.1 | Refresh/add notebook_model_curves.png | Results. SSE, R² and silhouette for both perspectives. |
| [ ] | 30.2 | Refresh/add notebook_full_ward_trees.png | Theory or appendix. Perspective Ward trees, last 20 branches. |
| [ ] | 32.1 | Add silhouette_behaviour.png | Model selection. K=2,5,6,7. Check negative bars and the 0.7 guide. |
| [ ] | 32.2 | Add silhouette_value.png | Model selection. K=3,5,6,8. Sampled bars, whole-population counts. |
| [ ] | 43.1 | Add perspective_stability.png | Validation. Twenty ARI scores for each selected perspective model. |
| [ ] | 50.1 | Add som_behaviour_maps.png | Supporting SOM. Centered U-matrix and hit maps before/after training. |
| [ ] | 50.2 | Add som_value_maps.png | Supporting SOM. Same display for Value. |
| [ ] | 52.1 | Add som_behaviour_features.png | Supporting SOM. Before/after feature weights, matching pair scales. |
| [ ] | 52.2 | Add som_value_features.png | Supporting SOM. Value feature weights. |
| [ ] | 56.1 | Add som_perspective_scores.png | Model comparison. Only Behaviour and Value. |
| [ ] | 61.1 | Add perspective_sizes.png | Selected profiles. Seven Behaviour and three Value groups. |
| [ ] | 66.1 | Add perspective_profiles.png | Selected profiles. Standardized feature means. |
| [ ] | 73.1 | Optional perspective_revenue.png | Appendix. Customer and recorded revenue shares by perspective. |
| [ ] | 79.1 | Refresh/add notebook_cross_counts.png | Integration. Counts and within-Behaviour percentages. |
| [ ] | 87.1 | Add adjusted_residuals.png | Association analysis. Residuals and significance stars. |
| [ ] | 91.1 | Add ward_final_count_scores.png | Integration. k=2–8 comparison and selected eight groups. |
| [ ] | 91.2 | Add ward_combination_tree.png | Integration. Combination tree with customer counts. |
| [ ] | 95.2 | Add ward8_projections.png | Final results. PCA, t-SNE and UMAP on the same sampled IDs. |
| [ ] | 97.1 | Add ward8_silhouette.png | Final validation. Individual silhouette bands, complete −1 to 1 range. |
| [ ] | 99.3 | Refresh/add notebook_profiles.png | Final profiles. Eight standardized rows and customer sizes. |
| [ ] | 107.1 | Add ward8_revenue.png | Final profiles. Customer and recorded revenue shares. |
| [ ] | 107.2 | Add ward8_plans.png | Final profiles or appendix. Shares among known plans. |

## Superseded figures and stored assets

- [ ] Replace the seven-business-segment map, seven-row profile heatmap, seven-segment projections and all S1+S4 figures wherever used. Use the eight-group figures above.
- [ ] Omit Full-feature SOM, direct Full model experiments and obsolete combination-merge sensitivity plots from the final narrative.
- [ ] Stored assets remain historical until their source is verified. Check model_comparison, final_profiles, integrated_sensitivity and their PDF alternatives, merge_dendrogram.png, notebook_silhouette_bands.png, notebook_context.png and notebook_distributions.png before reuse.
- [ ] Keep one observed distribution figure in the main report. Existing observed_distributions and preparation_distributions copies can remain unused if redundant.

## Final run and packaging

- [x] Remove unused imports, the obsolete segment-row helper, unused constants and write-only model/scaler/SOM-label caches. Preserve the active analysis and saved outputs; refresh figure source positions after removing the empty helper cell.

- [x] Move all imports into the first code cell and all reusable functions into commented setup cells immediately after it. Preserve function bodies, calculation logic, Markdown and saved outputs. Refresh figure source positions after this reorganization.

1. [ ] Restart the kernel, run every cell and save the notebook. Confirm the population, 7/3 perspective counts, all 21 populated combinations and the eight final counts. Check for errors and review the scores against the narrative.
2. [ ] Check the two SOM runs use 25×25, 20,000 updates, sigma 3.0, learning rate 0.2 and seed 42. The U-matrix uses green/white/black around the trained median; hit maps use white/green counts.
3. [ ] Check export_notebook_outputs.py and NotebookOutputs/manifest.json. The exporter now opens Group17_Clustering_Code.ipynb, but its selectors and captions still describe the seven-business-segment version. For example, it expects an image at cell 70, while current cell 70 contains profile-name tables. Rebuild the selector map and regenerate the manifest and active LaTeX output inputs together. The saved manifest still names Group17_Clustering.ipynb and has a different hash.
4. [x] Verify the submitted filename against the guidelines. They specify GroupXX_Clustering_Code.ipynb, and the final source is now Group17_Clustering_Code.ipynb. The previous file is saved as Group17_Clustering_Code_Backup.ipynb.
5. [ ] Check export_figures.py and export_preprocessing_figures.py. Both point to Group17_Clustering_Code.ipynb, but they use old deliverable2 CSVs and section descriptions. The preparation export also reads the old imputation_validation.csv. Refresh these inputs and the associated manifests. preparation_manifest.json still records 15,448 eligible members and 3,351 members with imputed values instead of 15,393 and 3,336. This audit did not run either exporter.
6. [ ] Add selected figures and captions to the active LaTeX chapters. Update manifests and report README after export. Build the report and check that fig:preparation-distributions resolves.
7. [ ] Review the built PDF for old labels, population mismatches, placeholders, unresolved references, clipped text and unreadable charts.
