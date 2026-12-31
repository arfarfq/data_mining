## 10. Comparison of Clustering Algorithms

K-means, K-means++ and Ward Clustering were implemented to Behaviour and Value perspectives independently. For each clustering method, cluster count was calculated ranging from 2 cluster to 8 clusers.  

- **K-means (Random):** The initialisation of centroids happens randomly. The algorithm ran 20 times for each value of K and the solution with the lowest SSE was kept. 

- **K-means++:** The initialisation of centroids occurs using a probability-based, observations further from existing centroids are favoured for initialisation. The algorithm also ran 20 times for each value of K and the solution with the lowest SSE was kept. 

- **Hierarchical Clustering (Ward):** Cluster are incrementally merged while trying to minimise the increase in within-cluster variance. The algorithm eventually creates a cluster containing all observations, the resulting hierachy was therefor cut at each candidate number of clusters.

Evalution was conducted with the following metrics:
measuring the total squared differences between observed and predicted values

Measures the total squared differences between observed and predicted values

| Metric | Interpretation |
|---|---|
| SSE | Measures the total squared differences between observed and predicted values. Lower values indicate more compact clusters. |
| R² | Measures the proportion of total variability explained by the clusters. |
| Silhouette coefficient | Measures the coherence of clusters where higher values are preferable. |
| Cluster size distribution | Assesses the relative size and practical relevance of each cluster. |

SSE and R² were evaluated using all aligible 15,448 members, whereas silhouette coefficients were calculated using only a random sample of 2,000. This was done to reduce computational costs. The same sample was used for each evaluation to ensure comparability.

Generally, R² is proportional and SSE is inversely proportion to cluster count. These metrics were therefore considered alongside cluster separation, size and business interpretability.

## 11. Visual Evaluation of Clustering Solutions
In additional top the numerical results previously presented, it is helpful to assess the mosy suitable clusters visually.

- **Elbow method (SSE):** The elbow method identifies the point at which increasing the number of clusters produces diminishing returns of within-cluster variability. It is done by identiying the 'elbow' shaped bend in the plot. 

- **Explained variance (R²):** Evaluates how much of the variability is explained by the increase of amount of clusters.

- **Average silhouette coefficient:** Calculates the silhouette coefficient for each observation and plots the average for each number of clusters to compare cohesion and separation across clustering methods.

- **Ward dendrograms:** Depicts the hierarchical merging process of the Ward algorithm. It highlights large merge distances that can be suitable boundaries.

These diagnostics were evaluated across solutions ranging from 2 to 8 clusters.

### 11.1 Silhouette Band Plots

Silhouette band plots were generated for selected K-means++ solutions
using the same random sample of 2,000 members to assess cluster sizes,
cohesion and separation.

The following candidate solutions were examined:

- **Behaviour:** K = 3, 4, 5 and 6.
- **Value:** K = 3, 4, 5 and 6.

The plots can be interpreted as follows:

- **Band thickness:** Represents the number of sampled observations
  assigned to each cluster.
- **Bar length:** Indicates how well each observation fits its assigned
  cluster. Higher positive values indicate better separation.
- **Solid vertical line:** Represents a silhouette coefficient of zero.
  Negative values suggest that observations may fit another cluster better.
- **Dashed vertical line:** Represents the average silhouette coefficient
  across the sampled observations.