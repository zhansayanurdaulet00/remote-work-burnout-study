# Results and Interpretation

## 1. Overview of the Results

This section presents the statistical findings of the study examining the relationships between remote work arrangements, psychosocial factors, and employee emotional burnout.

The analysis was conducted using a dataset containing 229 observations. The main outcome variable was employee burnout (BK). The explanatory variables included telepressure (TP), job autonomy (AUT), availability norms (Socnorm), work outside regular working hours (Werk_buitenwerktijd), and work arrangement.

The statistical analysis included reliability assessment, descriptive statistics, Spearman correlation analysis, multiple linear regression with HC3 robust standard errors, Kruskal–Wallis group comparisons, and predictive model evaluation using five-fold cross-validation.

The results are interpreted in relation to the three research questions and corresponding hypotheses.

## 2. Reliability Analysis

Internal consistency was evaluated using Cronbach's alpha to assess the reliability of the questionnaire scales.

The results indicated high internal consistency across all four main constructs:

| Construct | Cronbach's Alpha |
|---|---:|
| Burnout | 0.947 |
| Telepressure | 0.898 |
| Job Autonomy | 0.853 |
| Availability Norms | 0.915 |

All Cronbach's alpha coefficients exceeded the commonly used threshold of 0.70. This indicates good to excellent internal consistency among the items within each scale.

The burnout scale showed the highest reliability (α = 0.947), followed by availability norms (α = 0.915), telepressure (α = 0.898), and job autonomy (α = 0.853).

Overall, the reliability results support the use of these composite measures in the subsequent statistical analyses.

## 3. Spearman Correlation Analysis

Spearman's rank correlation was used to examine the direction and strength of associations between psychosocial factors and burnout.

The analysis revealed a statistically significant positive association between telepressure and overall burnout (ρ = 0.336, p < 0.001, N = 229). This indicates that employees reporting greater pressure to respond to work-related communications also tended to report higher burnout levels.

Job autonomy showed a statistically significant negative association with burnout (ρ = -0.319, p < 0.001, N = 229). This suggests that employees with greater perceived autonomy tended to report lower burnout levels.

Availability norms were positively associated with burnout (ρ = 0.205, p = 0.0018). A positive association was also observed between telepressure and availability norms (ρ = 0.457, p < 0.001).

After-hours work, however, did not show a statistically significant bivariate association with overall burnout (ρ = -0.012, p = 0.861).

The main correlation results are summarized below:

| Variable Pair | Spearman's ρ | p-value | Interpretation |
|---|---:|---:|---|
| Telepressure – Burnout | 0.336 | < 0.001 | Significant positive association |
| Job Autonomy – Burnout | -0.319 | < 0.001 | Significant negative association |
| Availability Norms – Burnout | 0.205 | 0.0018 | Significant positive association |
| After-hours Work – Burnout | -0.012 | 0.861 | Not significant |

These findings provide evidence that psychosocial factors, particularly telepressure and job autonomy, are associated with employee burnout. However, correlation analysis does not establish causal relationships.

## 4. Multiple Linear Regression Analysis

A multiple linear regression model was estimated to examine whether work arrangement and psychosocial factors were associated with employee burnout when considered simultaneously.

The dependent variable was overall burnout (BK). The independent variables included work arrangement, after-hours work, telepressure, job autonomy, and availability norms.

HC3 heteroscedasticity-robust standard errors were applied to account for potential heteroscedasticity and obtain robust statistical inference.

### 4.1. Overall Model Performance

The regression model was statistically significant (F = 9.289, p < 0.001).

The model explained approximately 20.3% of the variation in employee burnout (R² = 0.203), while the adjusted R² was 0.181. This indicates that the included predictors accounted for a portion of the observed variation in burnout.

| Model Statistic | Value |
|---|---:|
| R-squared | 0.203 |
| Adjusted R-squared | 0.181 |
| F-statistic | 9.289 |
| Prob (F-statistic) | 4.36 × 10⁻⁹ |
| Number of observations | 229 |
| Covariance estimator | HC3 |

### 4.2. Regression Coefficients

The regression results showed that telepressure had a statistically significant positive association with burnout (β = 0.4722, p = 0.0005).

Holding the other predictors constant, a one-unit increase in telepressure was associated with an estimated 0.4722-unit increase in burnout. This suggests that employees experiencing stronger pressure to respond to work-related communications tended to report higher burnout.

Job autonomy demonstrated a statistically significant negative association with burnout (β = -1.1490, p = 0.0008). A one-unit increase in autonomy was associated with an estimated 1.1490-unit decrease in burnout, holding the other predictors constant.

Work arrangement was also relevant. Compared with the reference category of full-time work from home, part-time work from home was associated with significantly lower burnout (β = -5.4574, p = 0.0013).

However, the difference between employees with no work from home and the full-time work-from-home reference group was not statistically significant (β = -2.9451, p = 0.4125).

After-hours work (β = -0.0250, p = 0.8164) and availability norms (β = 0.2950, p = 0.2158) were not statistically significant predictors in the adjusted model.

The coefficient results are summarized below:

| Predictor | Coefficient | p-value | Result |
|---|---:|---:|---|
| Telepressure | 0.4722 | 0.0005 | Significant positive association |
| Job Autonomy | -1.1490 | 0.0008 | Significant negative association |
| After-hours Work | -0.0250 | 0.8164 | Not significant |
| Availability Norms | 0.2950 | 0.2158 | Not significant |
| Part-time Work from Home | -5.4574 | 0.0013 | Significant negative association |
| No Work from Home | -2.9451 | 0.4125 | Not significant |

Overall, the regression results indicate that telepressure and job autonomy remain significantly associated with burnout after controlling for the other included predictors.

The difference between the correlation and regression findings for availability norms is also noteworthy. Although availability norms showed a significant positive bivariate correlation with burnout, they were not statistically significant in the adjusted regression model. This may indicate that their association overlaps with other psychosocial predictors included in the model.

These findings should be interpreted as statistical associations rather than evidence of causal effects.

## 5. Predictive Model Evaluation

Five-fold cross-validation was used to compare the predictive performance of models containing different groups of explanatory variables.

The models were evaluated using Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and the coefficient of determination (R²).

The following models were compared:

- **M0:** Mean baseline model.
- **M1:** Work arrangement only.
- **M2:** After-hours work.
- **M3:** Telepressure and availability norms.
- **M4:** Telepressure, availability norms, and job autonomy.

The results are presented below:

| Model | RMSE | MAE | R² |
|---|---:|---:|---:|
| M0 – Mean Baseline | 12.7134 | 10.0293 | -0.0065 |
| M1 – Work Arrangement | 12.7029 | 9.8905 | -0.0049 |
| M2 – After-hours Work | 12.7660 | 9.9553 | -0.0149 |
| M3 – Telepressure and Norms | 12.0311 | 9.3320 | 0.0986 |
| M4 – Psychosocial Predictors with Autonomy | 11.8006 | 9.2476 | 0.1328 |

Among the evaluated models, M4 demonstrated the best predictive performance, with the lowest RMSE (11.8006) and MAE (9.2476), as well as the highest R² (0.1328).

Compared with the work-arrangement-only model (M1), M4 reduced RMSE by approximately 7.10% and MAE by approximately 6.50%. Its R² also increased from -0.0049 to 0.1328.

Compared with the mean baseline model (M0), M4 reduced RMSE by approximately 7.18% and MAE by approximately 7.80%.

These findings suggest that adding psychosocial predictors, particularly telepressure and job autonomy, improved predictive performance compared with using work arrangement alone.

However, predictive performance remained moderate. The cross-validation results provide descriptive evidence of improvement, but no formal statistical test of the differences between model performance estimates was conducted.

## 6. Differences Across Work Arrangements

The Kruskal–Wallis test was used to examine whether burnout-related outcomes differed across the three work arrangement groups.

This non-parametric test was selected to compare outcome distributions across independent groups without requiring the assumption of normally distributed data.

The results showed statistically significant differences across work arrangements for overall burnout (BK), exhaustion (Uitputting), and mental distance (Mentdist).

| Outcome | H-statistic | p-value | Epsilon-squared |
|---|---:|---:|---:|
| Overall Burnout (BK) | 8.4247 | 0.0148 | 0.0284 |
| Exhaustion (Uitputting) | 6.1600 | 0.0460 | 0.0184 |
| Mental Distance (Mentdist) | 9.2336 | 0.0099 | 0.0320 |
| Telepressure (TP) | 3.4139 | 0.1814 | 0.0063 |

The results indicate that overall burnout differed significantly across work arrangements (H = 8.4247, p = 0.0148). Significant group differences were also observed for exhaustion (p = 0.0460) and mental distance (p = 0.0099).

In contrast, telepressure did not differ significantly across the work arrangement groups (p = 0.1814).

The epsilon-squared values were relatively small, suggesting that the observed group differences had small effect sizes.

Importantly, the Kruskal–Wallis test identifies whether at least one group differs from another, but it does not identify the specific pairs of groups that differ. Therefore, post-hoc pairwise comparisons with an appropriate multiple-testing correction are required before making conclusions about individual group differences.

## 7. Hypothesis Evaluation

The statistical findings were evaluated against the three research hypotheses.

**H1: Higher telepressure is positively associated with employee burnout, while greater job autonomy is negatively associated with burnout.**

The results supported H1.

Telepressure showed a significant positive correlation with burnout (ρ = 0.336, p < 0.001) and remained a significant positive predictor in the multiple regression model (β = 0.4722, p = 0.0005).

Job autonomy showed a significant negative correlation with burnout (ρ = -0.319, p < 0.001) and a significant negative regression coefficient (β = -1.1490, p = 0.0008).

Therefore, both relationships were consistent with the expected directions.

Availability norms also showed a significant positive bivariate association with burnout, but they were not statistically significant in the adjusted regression model. After-hours work did not show a significant association with burnout in either the correlation or adjusted regression analysis.

**H2: Burnout levels differ across work arrangements.**

The results supported H2.

The Kruskal–Wallis test identified statistically significant differences in overall burnout across work arrangement groups (H = 8.4247, p = 0.0148).

Significant differences were also observed for exhaustion and mental distance. However, the specific group pairs responsible for these differences require further post-hoc analysis.

**H3: Psychosocial predictors improve burnout prediction beyond work arrangement alone.**

The results provided descriptive support for H3.

The model including psychosocial predictors and job autonomy (M4) performed better than the work-arrangement-only model (M1). RMSE decreased by approximately 7.10%, MAE decreased by approximately 6.50%, and R² increased from -0.0049 to 0.1328.

Nevertheless, the improvement should be interpreted cautiously because no formal statistical comparison between predictive model performances was conducted.

## 8. Overall Interpretation

The findings suggest that employee burnout is associated with several psychosocial and work-related factors, although their statistical contributions differ depending on the analytical method used.

Telepressure consistently demonstrated a positive association with burnout across both correlation and regression analyses. This suggests that pressure to remain responsive to work-related communications may be an important factor associated with employee psychological strain.

Job autonomy showed a consistent negative association with burnout, indicating that greater perceived control over work activities is associated with lower burnout levels.

Work arrangement was also relevant. The group comparison analysis indicated differences in burnout across work arrangements, while the regression model showed significantly lower burnout among part-time work-from-home employees compared with the full-time work-from-home reference group.

However, after-hours work and availability norms did not demonstrate statistically significant independent associations in the adjusted regression model. Their relationships with burnout may overlap with other explanatory variables or depend on additional contextual factors.

The predictive analysis further indicated that psychosocial predictors improved model performance beyond work arrangement alone. Nevertheless, the relatively modest R² values suggest that burnout is influenced by additional factors not fully captured by the current dataset.

Overall, the findings emphasize the importance of considering both work arrangements and psychosocial working conditions when examining employee burnout.

Because the study uses cross-sectional secondary survey data, the results cannot establish causal relationships or determine how burnout changes over time.

## 9. Summary of Main Findings

The main findings can be summarized as follows:

- All four main measurement scales demonstrated good to excellent internal consistency, with Cronbach's alpha values ranging from 0.853 to 0.947.
- Telepressure was positively associated with burnout, while job autonomy was negatively associated with burnout.
- Telepressure and job autonomy remained statistically significant predictors in the multiple regression model.
- Part-time work from home was associated with lower burnout compared with full-time work from home in the adjusted regression model.
- Overall burnout, exhaustion, and mental distance differed significantly across work arrangement groups.
- The predictive model incorporating psychosocial factors and job autonomy performed better than the work-arrangement-only model.
- The results support the importance of psychosocial factors in understanding employee burnout, while the cross-sectional design limits causal interpretation.

In conclusion, the study provides evidence that psychosocial factors, particularly telepressure and job autonomy, are significantly associated with employee burnout alongside work arrangement. The findings should be interpreted as associations rather than causal effects.
