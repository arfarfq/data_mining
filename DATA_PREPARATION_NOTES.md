# Data preparation decisions and open questions

## Recorded zero lifetime revenue

After exact deduplication, 1,742 of 15,450 members (11.3%) have a recorded lifetime value of zero. This count covers explicit zeros and excludes missing, unparseable, and negative amounts.

| Recorded total visits | Members with zero revenue |
| --- | ---: |
| At least one | 1,725 |
| Exactly zero | 9 |
| Negative (invalid count) | 8 |

**Pending decision.** Retain these members and preserve the recorded zeros in the baseline. Before treating any zeros as missing, check the billing definition or source records. Cross-check plan tier, badge swipe dates, and recent-period visits to identify inconsistencies. These activity fields cannot establish what a member paid. If the source confirms that some zeros stand for unknown revenue, mark those cases as missing and compare imputation against the baseline. Log transformation and upper percentile capping both leave zero unchanged.

## Renewals and membership status

The course data dictionary defines `n_renewals` as the number of times the membership was renewed. There are 7,642 members with a positive recorded renewal count, including 830 with zero recorded revenue. A positive count establishes a recorded renewal. It does not give the renewal date or current status.

The course defines `membership_end` as the first recorded membership end. Current status would require a reliable status field or a subscription history and a confirmed observation date. Keep first-period duration as an audit field and leave it out of the clustering features as a measure of total tenure.

## Preprocessing order

The current notebook cleans and flags invalid values, fills missing values with each feature's median, compares alternative treatments of the upper tail, and then scales the treated features. The cap thresholds are estimated from the observed cleaned values before filling missing entries. Log transformation compresses large values. A percentile cap limits large values while retaining the original units. Scaling puts the resulting feature columns on comparable scales for distance calculations.
