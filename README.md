# The Impact of Remote Work Formats on Employee Emotional Burnout: Focusing on Boundary Blurring and Psychosocial Stressors

**Research Project — Statistics and Data Science**

## 1. Research Overview

This research examines the relationship between remote work formats, work-life boundary blurring, psychosocial stressors, and employee emotional burnout.

The study focuses on telepressure, autonomy, social norms, and work-related activities outside regular working hours.

## 2. Research Objectives

- Examine the relationship between psychosocial factors and employee burnout.
- Compare burnout outcomes across different remote work formats.
- Evaluate the internal consistency of questionnaire scales.
- Investigate the relationships between telepressure, autonomy, social norms, and burnout.
- Explore the potential moderating role of work format.

## 3. Dataset

The study uses secondary quantitative survey data from the DANS Data Station repository.

**Dataset:** Data social norm, telepressure, autonomy, burnout

**Source:** DANS Data Station

**Dataset DOI:** https://doi.org/10.17026/DANS-Z9B-7FEJ

**Original dataset:** https://ssh.datastations.nl/dataset.xhtml?persistentId=doi:10.17026/DANS-Z9B-7FEJ

- Final analytical sample: 229 observations.
- Data type: Secondary quantitative survey data.
- Raw data are not redistributed in this repository unless permitted by the original data license.

## 4. Research Variables

- Work format
- Emotional exhaustion
- Mental distance
- Emotional impairment
- Cognitive impairment
- Telepressure
- Autonomy
- Social norms
- Work outside regular working hours

## 5. Statistical Methods

The research uses the following statistical techniques:

- Descriptive statistics
- Cronbach's alpha reliability analysis
- Spearman rank correlation
- Kruskal–Wallis test
- Multiple linear regression
- HC3 heteroscedasticity-robust standard errors
- Moderation analysis

## 6. Repository Structure

```text
remote-work-burnout-study/
│
├── data/
│   └── sample/
│       └── dataset_source.txt
│
├── figures/
│   ├── correlation_heatmap.png
│   └── exhaustion_by_work_format.png
│
├── notebooks/
│   └── remote_work_burnout_final_analysis.ipynb
│
├── outputs/
│   ├── correlation_results.csv
│   ├── descriptive_statistics.csv
│   └── kruskal_results.csv
│
├── paper/
│
├── src/
│   ├── data_preprocessing.py
│   ├── statistical_analysis.py
│   ├── visualization.py
│   └── main.py
│
├── config.yaml
├── environment.yml
├── requirements.txt
├── .gitignore
├── Dockerfile
├── LICENSE
└── README.md
```

## 7. Installation

Clone the repository:

```bash
git clone https://github.com/zhansayanurdaulet00/remote-work-burnout-study.git

cd remote-work-burnout-study
```

Create and activate the Conda environment:

```bash
conda env create -f environment.yml

conda activate burnout-study
```

Alternatively, install dependencies using pip:

```bash
pip install -r requirements.txt
```
## 8. Dataset Preparation

Download the original dataset from the official DANS Data Station repository.

Place the dataset in:

```text
data/sample/burnout_remote_work.csv
```

The original dataset is not included in this repository unless redistribution is permitted.

## 9. Running the Analysis

Run the main analysis pipeline:

```bash
python src/main.py
```

Alternatively, open the Jupyter Notebook:

```text
notebooks/remote_work_burnout_final_analysis.ipynb
```

Run the notebook cells sequentially after providing the required dataset.

## 10. Research Outputs

The analysis generates:

- Descriptive statistics tables.
- Spearman correlation results.
- Kruskal–Wallis test results.
- Correlation heatmaps.
- Exhaustion comparison visualizations.

Results are saved in the `outputs/` and `figures/` directories.

## 11. Authors

**Zhansaya Nurdaulet and Nazerke Kabygali**

School of Digital Technologies  
Statistics and Data Science  
Narxoz University  
Almaty, Kazakhstan

## 12. License

This project is distributed under the MIT License. The original dataset remains subject to its own access and redistribution conditions.
