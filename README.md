# Predicting 30-Day Hospital Readmission in Diabetic Patients

**Status: in progress.** Data cleaning, exploration and two baseline models are done. Next: XGBoost, final testing, model explanations and an app.

## Question
Which diabetic patients are likely to be readmitted within 30 days of discharge, and how do medication changes and HbA1c testing relate to that risk?

## Data
[UCI Diabetes 130-US Hospitals, 1999-2008](https://archive.ics.uci.edu/dataset/296) (CC BY 4.0): 101,766 hospital stays and 50 columns. After removing stays that ended in death or hospice care and keeping each patient's first stay, 69,990 patients remain. Of these, 9.0% were readmitted within 30 days.

## What the data shows
- **Earlier inpatient stays are the strongest signal:** 8.1% readmitted with none in the previous year, 29.3% with four or more.
- **Discharge destination matters:** 19.2% for patients sent to another hospital or rehab, 6.9% for patients sent home.
- **Insulin:** 10.5% when the dose was lowered, 8.3% for patients not on insulin.
- **HbA1c result alone is a weak signal:** rates range only from 8.2% to 9.1%.

These are patterns, not proof of cause.

![Readmission by earlier inpatient stays](images/readmission_by_prior_inpatient.png)

![Readmission by insulin change](images/readmission_by_insulin.png)

## Baseline models
Average scores from 5-fold cross-validation on the training data. The test set has not been used yet.

| Model | ROC-AUC | PR-AUC | Recall | Precision |
|---|---|---|---|---|
| Always "no" | 0.500 | 0.090 | 0.000 | 0.000 |
| Logistic regression | 0.643 | 0.157 | 0.533 | 0.138 |
| Random forest | 0.650 | 0.167 | 0.492 | 0.147 |

## Notebooks
1. `01_cleaning.ipynb`: cleaning, target and medication features
2. `02_eda.ipynb`: ten charts with takeaways
3. `03_modeling.ipynb`: train/test split and model comparison

## How to run
1. Download the dataset from UCI and put the CSV files in `data/raw/`.
2. Create a virtual environment and run `pip install -r requirements.txt`.
3. Create the folder `data/processed/`, then run the notebooks in order.

## Data dictionary (key columns)
| Column | Meaning |
|---|---|
| `readmitted` | `<30` = within 30 days, `>30` = later, `NO` = none recorded |
| `A1Cresult` | HbA1c result: `None` = not measured, `Norm`, `>7`, `>8` |
| `insulin` | `No` = not prescribed, `Steady`, `Up` or `Down` = dose change |
| `n_med_changes` | How many of nine diabetes drugs had a dose change (created) |
| `n_meds_active` | How many of the nine drugs the patient was on (created) |
| `time_in_hospital` | Length of stay in days |
| `number_inpatient` | Inpatient stays in the year before this one |
| `discharged_to` | Where the patient went after discharge, in groups (created) |
| `diag_1_group` | Main diagnosis, grouped from ICD-9 codes (created) |
