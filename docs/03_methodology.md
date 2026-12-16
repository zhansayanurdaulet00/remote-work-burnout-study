# Methodology

## 1. Research Design

This study employs a quantitative, cross-sectional research design based on secondary survey data. The main purpose is to investigate the relationships between remote work arrangements, psychosocial workplace factors, and employee burnout.

The research focuses on four main psychosocial factors:

- Workplace telepressure
- Job autonomy
- Availability norms
- Work outside regular working hours

The study examines how these factors are associated with employee burnout and whether burnout levels differ across work arrangements. Additionally, predictive models are compared to determine whether psychosocial factors improve burnout prediction beyond work arrangement alone.

The study uses statistical analysis to identify relationships, compare groups, and evaluate predictive performance. Since the dataset is cross-sectional, the findings are interpreted as associations rather than causal relationships.

## 2. Dataset Description

The study uses a secondary survey dataset obtained from the DANS Data Station. The dataset contains responses from 229 participants and includes 54 variables related to remote work, workplace communication, job autonomy, work-life boundaries, and employee burnout.

The dataset includes the following key variables:

- **Work arrangement (`Thuiswerk`):** describes the participants' remote work arrangements.
- **Work outside working hours (`Werk_buitenwerktijd`):** indicates whether employees perform work outside their regular working hours.
- **Telepressure (`TP`):** measures the perceived pressure to respond quickly to work-related messages.
- **Job autonomy (`AUT`):** represents employees' perceived control over their work.
- **Availability norms (`Socnorm`):** measure perceived expectations of being available for work-related communication.
- **Burnout (`BK`):** represents the overall employee burnout score.

The dataset also contains burnout dimensions, including exhaustion, mental distance, emotional impairment, and cognitive impairment. These variables provide additional information about different aspects of employee burnout.

## 3. Variables and Measurements

The study examines the relationships between psychosocial workplace factors and employee burnout.

**Dependent Variable**

- **Employee burnout (`BK`):** the main outcome variable used to measure employees' overall burnout level.

**Independent Variables**

- **Telepressure (`TP`):** perceived pressure to respond promptly to work-related messages.
- **Job autonomy (`AUT`):** the degree of control employees have over their work.
- **Availability norms (`Socnorm`):** perceived expectations of being available for work-related communication.
- **Work outside working hours (`Werk_buitenwerktijd`):** work performed beyond regular working hours.
- **Work arrangement (`Thuiswerk`):** the employee's remote work format.

**Additional Variables**

The dataset also includes burnout dimensions such as exhaustion, mental distance, emotional impairment, and cognitive impairment. These variables provide additional information about different aspects of employee burnout.

The main variables are analyzed using descriptive statistics, correlation analysis, group comparison tests, and regression models.

## 4. Statistical Methods

Several statistical methods are applied to analyze the dataset and investigate the research hypotheses.

**4.1. Descriptive Statistics**

Descriptive statistics are used to summarize the dataset, including the mean, standard deviation, minimum, maximum, and distribution of the main variables.

**4.2. Reliability Analysis**

Cronbach's alpha is used to assess the internal consistency of the multi-item scales measuring burnout, telepressure, job autonomy, and availability norms.

**4.3. Correlation Analysis**

Spearman's rank correlation is used to examine the direction and strength of associations between psychosocial workplace factors and employee burnout.

**4.4. Group Comparison**

The Kruskal–Wallis test is used to examine whether burnout levels differ across the three work arrangement groups. This non-parametric test is appropriate for comparing the distributions of a variable across multiple independent groups.

**4.5. Multiple Linear Regression**

Multiple linear regression is used to examine the relationships between psychosocial predictors and employee burnout while considering several predictors simultaneously.

Work arrangement is included as a categorical predictor using dummy variables. HC3 robust standard errors are used to account for potential heteroscedasticity.

**4.6. Predictive Model Evaluation**

Predictive models are compared using five-fold cross-validation. Model performance is evaluated using Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and the coefficient of determination (R²).

These methods provide complementary evidence about the relationships between workplace factors and burnout, differences between work arrangements, and the predictive value of psychosocial variables.

## 5. Regression Model and Evaluation Metrics

Multiple linear regression is used to examine how psychosocial workplace factors and work arrangements are associated with employee burnout.

The regression model can be expressed as:

\[
BK_i = \beta_0 + \beta_1 TP_i + \beta_2 AUT_i + \beta_3 Socnorm_i + \beta_4 W_i + \beta_5 D_{PT,i} + \beta_6 D_{NoWFH,i} + \varepsilon_i
\]

Where:

- \(BK_i\) represents the burnout score of participant \(i\).
- \(TP_i\) represents workplace telepressure.
- \(AUT_i\) represents job autonomy.
- \(Socnorm_i\) represents availability norms.
- \(W_i\) represents work outside regular working hours.
- \(D_{PT,i}\) is a dummy variable for part-time work from home.
- \(D_{NoWFH,i}\) is a dummy variable for no work from home.
- Full-time work from home is the reference category.
- \(\beta_0\) is the intercept.
- \(\beta_1,\ldots,\beta_6\) are regression coefficients.
- \(\varepsilon_i\) is the error term.

The predictive performance of the models is evaluated using the following metrics:

**Root Mean Squared Error (RMSE)**

Measures the average prediction error, giving greater weight to larger errors.

**Mean Absolute Error (MAE)**

Measures the average absolute difference between actual and predicted burnout scores.

**Coefficient of Determination (R²)**

Measures the proportion of variance in burnout scores explained by the model.

Five-fold cross-validation is used to evaluate model performance on different subsets of the data. The results are compared with a baseline model to determine whether adding psychosocial predictors improves prediction accuracy.

## 6. Data Preprocessing and Analytical Workflow

Before conducting the statistical analysis, the dataset is prepared and checked to ensure its suitability for analysis.

The data preprocessing stage includes the following steps:

1. Loading the survey dataset into the Python environment.
2. Inspecting the dataset structure, variable types, and descriptive information.
3. Checking for missing values and duplicate observations.
4. Identifying the variables required to test the research hypotheses.
5. Preparing the selected variables for statistical analysis.
6. Conducting descriptive, reliability, correlation, group comparison, and regression analyses.
7. Evaluating predictive models using five-fold cross-validation.
8. Creating visualizations and summarizing the analytical results.

Python is used as the main programming environment. The analysis relies on libraries such as Pandas, NumPy, SciPy, Statsmodels, Scikit-learn, and Matplotlib.

The analytical workflow is designed to support transparency, reproducibility, and consistency between the research questions, statistical methods, and reported findings.
