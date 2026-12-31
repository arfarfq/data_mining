## 12. Choosing candidate models

How many groups do we need to describe our members? Adding clusters usually lowers the sum of squared errors (SSE), because each member can sit closer to a cluster centre. The elbow plot shows where those gains start to taper off. We also looked at how much variation the groups explain (R²) and how well members fit their own group compared with the nearest alternative (silhouette).

We considered the size and profile of each group alongside those scores. An extra cluster is easier to justify when we can describe what its members have in common and why we would treat them differently.

### 12.1 What changes when we add one cluster?

Each row compares a solution with the one that has one fewer cluster. We report the percentage drop in SSE, the gain in R² and the change in silhouette. Reading these together shows when a closer fit comes at the cost of less distinct groups.

### 12.2 Which solutions look promising?

**Behaviour.** Two clusters give a clear broad split (silhouette 0.5370), but explain only 34.25% of the variation in visits and service use. Moving from five to six to seven clusters raises R² from 72.11% to 77.16% to 80.02%. Silhouette improves across those same cuts, from 0.4835 to 0.4982 to 0.5070. At eight it drops to 0.4410. We therefore looked more closely at five to seven groups, using two as a simple reference.

**Value.** The biggest step is from two to three groups. R² rises from 40.85% to 70.27%, and silhouette rises from 0.4288 to 0.5655. Ward gives almost identical scores at three. Eight groups explain more variation (91.57%), but the gain in silhouette over three groups is small (0.5736 versus 0.5655). We favoured three groups because their revenue and renewal patterns were easy to describe.