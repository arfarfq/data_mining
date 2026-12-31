## 7. Data Transformation and Standardisation

Two distinct matrices were created for the Behaviour and Value perspectives. This allowed independent clustering at a later stage. Two approaches were considered to reduce the effect of extreme values:

- **Logarithmic transformation:** `log1p` was applied to
  visit frequency, additional service consumption and lifetime revenue. It was specifically chosen as it reduces skewness while preserving zeros. This was considered the baseline perspective. 

- **Capping:** The alternate perspective capped values that exceeded the 99th percentile. Threshold were calculated from observed data before imputation. The 99th percentile was selected to cap highest 1% of data at the 99th percentile.

The renewal count feature was left untransformed. This decision was to preserve the destinction between successive renewals.  

Next, features were standardised using the `StandardScaler`. Standardisation was necessary to limit the impact of features unit scaling havingf a disproportionate impact on distance calculations. 

Lastly, spearman correlations between features in each persepctive.

## 8. Data Preparation Checks

Before analysis can begin, validations checks were conducted to confirm consistency and data integrity.

The checks included verification that:

- Identifiers were unique and aligned
- Negative numbers were removed
- Imputation preserved inital observations, including zeros
- Preprocessing produces complete and finite feature matrices
- Eligible members were present in both segmentation perspectives

Lastly, a summary was generated that reported on which member were included and exlcuded, imputed observations and data quality flags

## 9. Feature Distribution and Missing Value Analysis

The distributions of the six selected clustering features were examined for potential outliers, missing values and other relationships.

The perspectives contain the following:

- **Behaviour:** Includes attendance frequency alongside the usage of meeting rooms, event spaces and guest passes.

- **Value:** Includes features relating to members' financial contribution and renewal behaviour.

Outliers were identified as values that lay outside the 1.5 × Interquartile Range (IQR) rule,  specifically Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR. Despite this, outliers were retained as some services exhibited a high proportion of zeros which may produce a zero, or very small, IQR resulting in incorrectly falgging or deleteing valid observations. 

Log-transformed histograms were plotted to help visualise feature distributions. Spearman correlations were calculated to assess potential
redundancies between features.

### 9.1 Comparison of Median and KNN Imputation

Median imputation and K-Nearest Neighbours (KNN) Imputation, using five neighbours, were compared. This was done to see if any method prevailed in being objectively better at estimating missing values.  

The test was conducted by hiding randomly 5% of observed values for features that contained missing values. Each method was tested on how well it could recover the artifical missing value. They were both evaluated using the same masked observations.

KNN was applied on the log-transformed standardised features - again to limit the affects of unequal scaling and outliers. The algorithm was also applied seperately within each segmentation perspective, ensuring that missing values were estimated using only features from their respective perspective.

The performance of imputation was evaluated using the following metrics:

- **MAE:** Average absolute estimation error.
- **RMSE:** Assigns greater weight to larger estimation errors.
- **Log MAE:** Measures absolute errors while reducing the influence of extreme values.

Lower error metrics indicate better estimation accuracy. It is worth noting that random masking may not uncover underlying patterns in missingness in the dataset. 

**Interpretation of this run.** KNN lowers the error in the hidden cell for revenue and renewals, but the error in log space is greater for all three service quantities. The median imputaion method is clear and maintains the distinction between unknown amounts using
the imputation flags. It cannot be defended on the grounds that the service used
for missing values is equal to zero.
