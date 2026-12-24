# Predicting 30-Day Hospital Readmission in Diabetic Patients

**Status: in progress.** Setup and a first look at the data are done.

## Question
Which diabetic patients are likely to be readmitted within 30 days of discharge, and how do medication changes and HbA1c testing relate to that risk?

## Data
[UCI Diabetes 130-US Hospitals, 1999-2008](https://archive.ics.uci.edu/dataset/296) (CC BY 4.0): 101,766 hospital stays and 50 columns. The raw data is not stored in this repo. To run the notebook, download it and put the CSV files in `data/raw/`.

## First look (all hospital stays, before cleaning)
- 11.2% of stays were followed by a readmission within 30 days.
- HbA1c was not measured in 83.3% of stays.

## Data dictionary (key columns)
| Column | Meaning |
|---|---|
| `readmitted` | `<30` = within 30 days, `>30` = later, `NO` = none recorded |
| `A1Cresult` | HbA1c result: `None` = not measured, `Norm`, `>7`, `>8` |
| `insulin` | `No` = not prescribed, `Steady`, `Up` or `Down` = dose change |
| `change` | Whether diabetes medication was changed (`Ch` or `No`) |
| `diabetesMed` | Whether any diabetes medication was prescribed |
| `time_in_hospital` | Length of stay in days |
| `num_medications` | Number of different medications given during the stay |
| `number_inpatient` | Inpatient stays in the year before this one |
| `number_emergency` | Emergency visits in the year before this stay |
| `number_outpatient` | Outpatient visits in the year before this stay |
| `diag_1`, `diag_2`, `diag_3` | Primary and secondary diagnoses (ICD-9 codes) |
| `admission_type_id` | Type of admission, such as emergency or elective (see `IDS_mapping.csv`) |
| `discharge_disposition_id` | Where the patient went after discharge (see `IDS_mapping.csv`) |
| `admission_source_id` | Where the patient was admitted from (see `IDS_mapping.csv`) |