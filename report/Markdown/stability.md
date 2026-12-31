## 13. Would we find the same groups in a different sample?

We repeated the fit 20 times for the two K-means++ solutions we wanted to use: seven Behaviour groups and three Value groups. Each time, we drew 80% of eligible members without replacement, then repeated median imputation, the log transformation and scaling on that sample before fitting the model.

For the sampled members, we compared the new assignments with their assignments in the full dataset. We used the Adjusted Rand Index (ARI), which measures agreement even when cluster numbers change between fits. A score of 1 means the two fits group exactly the same members together.

### 13.1 Agreement across the 20 samples

The table gives the average ARI and its standard deviation for each model. The minimum shows how far agreement fell in the least consistent sample.

### 13.2 Variation between samples

Each boxplot shows the 20 scores for one model. Read the vertical scale alongside the table above, since even a narrow range of scores can look spread out when plotted.

### 13.3 What the stability scores tell us

Behaviour had a mean ARI of 0.9955 and a minimum of 0.9910. Value had a mean of 0.9995 and a minimum of 0.9987. Both models recovered nearly the same groups after we left out one fifth of the members and repeated preprocessing. This check covers the two selected K-means++ fits. We only compared Ward and the other cluster counts on the full dataset.