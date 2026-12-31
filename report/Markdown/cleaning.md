## 1. Setup and preparation decisions

Each row represents a member record. `raw` and `source_members` were preserved and changes were only made to `clean_members`.

| Issue | Decision |
|---|---|
| Exact duplicate rows | Remove exact copies; stop on conflicting repeated IDs. |
| Category/date formats | Reuse EDA aliases; parse ISO and day/month/year dates explicitly. |
| Invalid numeric values | Flag and replace invalid cells with missing; retain the member. Negative revenue remains in the source for review as a possible adjustment. |
| Recorded zero revenue | Preserve zero; activity does not establish a billing explanation. |
| Missing service quantities | Unknown, not automatically zero. Use observed medians as a provisional baseline and test alternatives later. |
| Service-flag contradictions | Flag; retain in baseline. Compare exclusion in sensitivity analysis. |
| End date 1970 / recency 999 | Flag and mask as candidate placeholders. Neither establishes current status. Recency excluded from baseline models. |
| Extreme positive values | Retain members; compare log and percentile-cap alternatives. |
| Sparse profiles | Exclude from common modelling population only if more than half of six inputs are missing; retain an audit table. |
| Identical profiles under different IDs | Flag, do not automatically delete distinct members. |




## 2. Load, deduplicate and verify the schema


## 3. Standardise stored representations
The standardisation of representations comes directly from deliverable 1. In the clean copy, missing values remain missing yet become `Unknown` in the profiling copy.

## 4. Mask invalid cells and audit uncertain relationships
Eligible ages were decided to be between 18–100. This decision was partly infleunced by the fact that people under the age of 18 may be viable clients but would likely exhibit behaviour very different from adults. An extension of this project could extend the age range. Other usage that was flagged and removed was negative counts, fractional counts and weekly usage more than seven. Zero weekly allowance was flagged but not changed. A swipe following the **first** end can be done after a renewal; mark it without deleting the swipe.

## 5. Feature Engineering and Customer Profiling

To support profiling, four features were engineered. 

| Feature | Description |
|---|---|
| `last_period_utilization_ratio` | Proportion of entitled visits used during the last period. |
| `addon_breadth` | Number of distinct additional services used. |
| `value_per_visit` | Lifetime revenue per recorded visit. |
| `first_period_days` | Duration of the first recorded membership period. |

Only ratios wit postive denominators were calculated. Utilisation that was above 100% was preserved. For Add-on breadth to be computed, all nine service indicators needed to be observed.

Additionally, a seperate profiling dataset was created that preserved the original measurement units and with missing categorical values labelled as `Unknown`.

## 6. Modelling Eligibility and Missing Value Treatment

Both segmentation perspectives used the same customer population, of about 15,448 customers. This was done to ensure that they could later be integrated into common clusters and compared. 

This choice meant that if a member failed to meet the inclusion criteria for one perspective, it was exlcuded from both perspectives.

Memebers who were missing more than half of the six features were exluded. Members who missed all the features within an individual perspective were flagged and saved in the audit. 

Median imputation was used to deal with missing values. The choice of using median imputation is explained later. Additionally, true values and imputed values can be distinguished as an imputed flag is included:

| Original value | Imputed value | Imputation flag |
|---|---:|---|
| 0 | 0 | False |
| NaN | 0 | True |
| 15 | 15 | False |


