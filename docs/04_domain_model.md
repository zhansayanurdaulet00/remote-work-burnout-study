# Domain Model

## 1. Research Model Overview

This study examines the relationships between remote work arrangements, psychosocial workplace factors, and employee burnout. The conceptual model focuses on workplace telepressure, job autonomy, availability norms, and work outside regular working hours as factors associated with employee burnout.

The study uses secondary cross-sectional survey data from the DANS Data Station. The analytical sample consists of 229 observations and 54 variables.

The conceptual model is designed to investigate statistical associations and predictive relationships rather than establish causal effects.

## 2. Main Components

### 2.1. Independent Variables

The main explanatory variables included in the study are:

- **Remote work arrangement (`Thuiswerk`):** the employee's work arrangement, including different levels of working from home.
- **Workplace telepressure (`TP`):** perceived psychological pressure to respond quickly to work-related messages.
- **Job autonomy (`AUT`):** the degree of control employees perceive over their work activities.
- **Availability norms (`Socnorm`):** perceived expectations regarding availability for work-related communication.
- **Work outside regular working hours (`Werk_buitenwerktijd`):** work performed beyond regular working hours.

### 2.2. Dependent Variable

- **Overall employee burnout (`BK`):** the main outcome variable representing the overall burnout score.

### 2.3. Additional Burnout Dimensions

The dataset also contains several burnout dimensions:

- Exhaustion (`Uitputting`)
- Mental distance (`Mentdist`)
- Emotional impairment (`Emotie`)
- Cognitive impairment (`Cognitie`)

These dimensions are examined as additional outcomes in the group comparison analysis.

## 3. Conceptual Relationships

The study investigates the following expected relationships:

- Higher workplace telepressure is expected to be positively associated with employee burnout.
- Greater job autonomy is expected to be negatively associated with employee burnout.
- Higher availability norms are examined in relation to employee burnout.
- Work outside regular working hours is examined as a potential correlate of burnout.
- Burnout levels are compared across different work arrangements.
- Psychosocial predictors are evaluated to determine whether they improve burnout prediction beyond work arrangement alone.

These relationships are examined using correlation analysis, group comparisons, multiple linear regression, and predictive model evaluation.

The conceptual model does not assume that the relationships are causal. All findings are interpreted as statistical associations based on the available cross-sectional data.

## 4. Research Model Diagram

The conceptual structure can be represented as follows:

```text
Remote Work Arrangement ─────────────┐
                                     │
Telepressure (TP) ───────────────────┤
                                     │
Job Autonomy (AUT) ──────────────────┤
                                     ├──> Overall Burnout (BK)
Availability Norms (Socnorm) ────────┤
                                     │
After-hours Work ────────────────────┘
```

The diagram summarizes the main variables examined in the study. The arrows represent relationships investigated through statistical analysis and should not be interpreted as causal effects.

## 5. Analytical Components

The research model is examined through the following analytical methods:

1. **Descriptive statistical analysis:** summarizes the main characteristics and distributions of the research variables.
2. **Reliability analysis:** evaluates the internal consistency of the burnout, telepressure, job autonomy, and availability norms scales using Cronbach's alpha.
3. **Correlation analysis:** uses Spearman's rank correlation to examine associations between psychosocial factors and burnout.
4. **Group comparison:** applies the Kruskal–Wallis test to investigate differences in burnout-related outcomes across work arrangement groups.
5. **Multiple linear regression:** estimates the associations between work arrangement, psychosocial factors, and overall burnout while considering the predictors simultaneously.
6. **Predictive model evaluation:** compares models using five-fold cross-validation and RMSE, MAE, and R² metrics.

## 6. Analytical Workflow

The analytical workflow consists of the following stages:

1. **Data Input:** The secondary survey dataset is obtained from the DANS Data Station and loaded into the Python environment.
2. **Data Preparation:** The dataset is inspected, and the variables required for the analysis are selected and prepared.
3. **Descriptive Analysis:** Descriptive statistics are calculated to understand the main characteristics of the data.
4. **Reliability Assessment:** Cronbach's alpha is calculated to evaluate the internal consistency of the measurement scales.
5. **Correlation Analysis:** Spearman correlation is used to examine relationships between psychosocial variables and burnout.
6. **Group Comparison:** Kruskal–Wallis tests are used to examine differences in burnout-related outcomes across work arrangements.
7. **Regression Analysis:** Multiple linear regression with HC3 robust standard errors is used to examine adjusted associations with overall burnout.
8. **Predictive Evaluation:** Predictive models are evaluated using five-fold cross-validation and compared using RMSE, MAE, and R².
9. **Results and Visualization:** Statistical findings are summarized in tables and visualized using Python.

## 7. Expected Outputs

The analytical workflow produces the following outputs:

- Descriptive statistics for the main research variables.
- Cronbach's alpha reliability coefficients.
- Spearman correlation results.
- Kruskal–Wallis group comparison results.
- Multiple regression estimates with HC3 robust standard errors.
- Predictive model performance metrics.
- Figures illustrating the main statistical findings.

## 8. Model Scope and Limitations

The domain model describes the variables and statistical relationships investigated in this study. It does not establish causal relationships.

The analysis is based on secondary cross-sectional survey data from 229 observations. Therefore, the results represent statistical associations within the observed sample and should not be interpreted as proof of causation.

The findings may not be generalizable to all employee populations, industries, or countries. In addition, the model includes only variables available in the original dataset and may not account for all factors associated with employee burnout.
