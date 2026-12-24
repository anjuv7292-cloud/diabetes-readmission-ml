# Predicting 30-Day Hospital Readmission in Patients with Diabetes

![Python](https://img.shields.io/badge/Python-3.15-3776AB) ![scikit-learn](https://img.shields.io/badge/scikit--learn-1.10-F7931E) ![XGBoost](https://img.shields.io/badge/XGBoost-3.5-337AB7) ![Streamlit](https://img.shields.io/badge/Streamlit-1.69-FF4B4B)

A machine learning project that predicts which patients with diabetes are likely to return to hospital within 30 days of discharge, with a focus on medication changes and HbA1c testing. It covers data cleaning, exploration, modelling, calibration, SHAP explanations and a small risk calculator app.

**Main result:** on 13,998 unseen patients, the final model caught 61% of readmissions while flagging 41% of patients (ROC-AUC 0.648).

![Risk calculator showing a higher-risk patient](images/app_high_risk.png)

## Why this matters
An early readmission is hard on the patient and costly for the hospital. Some may be preventable with better follow-up, such as a phone call, a medication review or an early clinic visit. Hospitals can't do this for everyone, so the question is who to prioritise.

With my PharmD background, I also wanted to know: **how do medication changes and HbA1c testing relate to that risk?**

## Data
[UCI Diabetes 130-US Hospitals, 1999-2008](https://archive.ics.uci.edu/dataset/296) (CC BY 4.0): 101,766 hospital stays and 50 columns. After removing stays that ended in death or hospice care and keeping each patient's first stay, 69,990 patients remain. Of these, 9.0% were readmitted within 30 days.

## Approach
1. **Clean:** remove death and hospice stays, keep one stay per patient so the same person can't be in both training and test data, and group diagnosis and discharge codes.
2. **Explore:** ten charts of readmission rates by patient, medication and hospital factors.
3. **Model:** compare logistic regression, random forest and tuned XGBoost with 5-fold cross-validation on the training data (80% of patients).
4. **Calibrate:** correct the risk scores so that 12% means about 12 in 100 similar patients.
5. **Choose the cut-off:** 8.8% predicted risk, picked on training data to catch about 60% of readmissions.
6. **Test once:** use the held-out 20% of patients a single time, after the model and cut-off were fixed.
7. **Explain:** use SHAP to see what drives the predictions.

## Results
### Model comparison (cross-validation on training data)
| Model | ROC-AUC | PR-AUC | Recall | Precision |
|---|---|---|---|---|
| Always "no" | 0.500 | 0.090 | 0.000 | 0.000 |
| Logistic regression | 0.643 | 0.157 | 0.533 | 0.138 |
| Random forest | 0.650 | 0.167 | 0.492 | 0.147 |
| XGBoost (tuned) | 0.645 | 0.167 | 0.511 | 0.141 |

XGBoost and random forest performed about the same. I took XGBoost forward because it is compact and works well with SHAP. Recall and precision here use each model's default cut-off, before calibration.

### Final test (13,998 unseen patients)
| Measure | Result |
|---|---|
| ROC-AUC | 0.648 |
| PR-AUC | 0.165 (a random model scores about 0.090) |
| Recall | 61.3% (771 of 1,257 readmissions caught) |
| Precision | 13.3% (about 1 in 7.5 flagged patients returned) |
| Patients flagged | 41.4% |
| Average predicted risk | 8.9% (actual rate: 9.0%) |

Accuracy is not the headline measure because always predicting "no" would be 91% accurate and catch nobody.

![Final evaluation charts](images/final_evaluation.png)

## Key insights
- **Discharge destination was the strongest factor in the model.** 19.2% of patients sent to another hospital or rehab were readmitted, against 6.9% of those sent home. Some of these may be continued care.
- **Risk rises with earlier hospital stays:** 8.1% were readmitted with none in the previous year, 29.3% with four or more.
- **Medication changes added little** once the model knew the other factors. On its own, a lowered insulin dose was linked to a higher rate (10.5%, against 8.3% for patients not on insulin).
- **HbA1c result was a weak signal.** Patients who were tested had slightly lower predicted risk, whatever the result.

These are patterns, not proof of cause.

![Factors that influence the predicted risk most](images/shap_importance.png)

![How key factors raise or lower the predicted risk](images/shap_direction.png)

## Risk calculator
The Streamlit app takes a patient's details and shows the predicted risk, compared with the average and the cut-off. It is an educational demo, not for clinical use.

## How to run
**App only** (the trained model is included):
```
git clone https://github.com/anjuv7292-cloud/diabetes-readmission-ml.git
cd diabetes-readmission-ml
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

**Full project:** download the dataset from UCI, put the CSV files in `data/raw/`, create the folder `data/processed/`, then run the notebooks in order.

| Notebook | What it does |
|---|---|
| `01_cleaning.ipynb` | Cleaning, target and medication features |
| `02_eda.ipynb` | Ten charts with takeaways |
| `03_modeling.ipynb` | Model comparison, calibration, cut-off and final test |
| `04_explainability.ipynb` | SHAP explanations and clinical interpretation |

## Limitations
- The data is from US hospitals between 1999 and 2008, so it may not reflect current care or other countries.
- Performance is modest. Useful details such as home support and medication adherence are not in the data.
- About 87% of flagged patients were not readmitted, so the model could only support low-cost follow-up, not treatment decisions.
- Only each patient's first recorded stay was used, and the model has not been tested in a real clinical setting.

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

## Author
**Anju V**, PharmD, moving into healthcare data science. [GitHub](https://github.com/anjuv7292-cloud)

Code is released under the [MIT License](LICENSE).
