from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="30-Day Readmission Risk", layout="wide")


@st.cache_resource
def load_model():
    """Load the saved model once and reuse it."""
    return joblib.load(Path(__file__).parent.parent / "models" / "model.joblib")


saved = load_model()
model, defaults, cutoff = saved["model"], saved["defaults"], saved["threshold"]
AVERAGE_RISK = 0.09  # 9.0% of patients in the data were readmitted within 30 days

st.title("30-Day Readmission Risk for Patients with Diabetes")
st.caption("Educational demo built on US hospital data from 1999 to 2008. Not for clinical use.")

inputs, result = st.columns([3, 2], gap="large")

with inputs:
    st.subheader("This hospital stay")
    a, b = st.columns(2)
    age = a.selectbox("Age group", range(0, 100, 10), index=6, format_func=lambda x: f"{x}-{x + 9}")
    days = b.slider("Days in hospital", 1, 14, 4)
    diagnosis = a.selectbox("Main diagnosis", [
        "Circulatory", "Diabetes", "Respiratory", "Digestive", "Genitourinary",
        "Injury", "Musculoskeletal", "Neoplasms", "Other"])
    discharge = b.selectbox("Discharged to", [
        "Home", "Home with care", "Nursing facility", "Hospital or rehab", "Left against advice"])
    n_diagnoses = a.slider("Number of diagnoses", 1, 16, 7)
    n_medications = b.slider("Number of medications (all types)", 1, 40, 15)

    st.subheader("Visits in the past year")
    a, b, c = st.columns(3)
    inpatient = a.number_input("Hospital stays", 0, 15, 0)
    emergency = b.number_input("Emergency visits", 0, 20, 0)
    outpatient = c.number_input("Outpatient visits", 0, 40, 0)

    st.subheader("Diabetes care")
    a, b = st.columns(2)
    a1c = a.selectbox("HbA1c result", ["None", "Norm", ">7", ">8"],
                      format_func={"None": "Not tested", "Norm": "Normal", ">7": "Above 7%", ">8": "Above 8%"}.get)
    insulin = b.selectbox("Insulin", ["No", "Steady", "Up", "Down"],
                          format_func={"No": "Not on insulin", "Steady": "Same dose",
                                       "Up": "Dose increased", "Down": "Dose decreased"}.get)
    other_meds = a.selectbox("Other diabetes medicines", range(0, 6))
    other_changes = b.selectbox("How many of these had a dose change?", range(0, other_meds + 1))

# Work out the medicine columns from the answers, so they always agree with each other
n_active = other_meds + int(insulin != "No")
n_changes = other_changes + int(insulin in ["Up", "Down"])

# Start from typical values, then fill in this patient's answers
patient = {**defaults,
           "age_num": age, "time_in_hospital": days,
           "num_medications": n_medications, "number_diagnoses": n_diagnoses,
           "number_inpatient": inpatient, "number_emergency": emergency, "number_outpatient": outpatient,
           "diag_1_group": diagnosis, "discharged_to": discharge,
           "A1Cresult": a1c, "insulin": insulin,
           "n_meds_active": n_active, "n_med_changes": n_changes,
           "change": "Ch" if n_changes > 0 else "No",
           "diabetesMed": "Yes" if n_active > 0 else "No"}
risk = model.predict_proba(pd.DataFrame([patient]))[0, 1]

with result:
    st.subheader("Predicted risk")
    st.metric("Chance of readmission within 30 days", f"{risk:.1%}")
    st.write(f"About **{risk * 100:.0f} in 100** similar patients would be readmitted. "
             f"The average is {AVERAGE_RISK * 100:.0f} in 100.")
    if risk >= cutoff:
        st.warning(f"**Higher risk:** at or above the {cutoff:.1%} cut-off. Consider an early follow-up call.")
    else:
        st.success(f"**Lower risk:** below the {cutoff:.1%} cut-off. Usual follow-up.")

    with st.expander("How to read this"):
        st.write("The model is a calibrated XGBoost trained on 55,992 patients. On 13,998 unseen patients it "
                 "caught 61% of readmissions, and about 1 in 7.5 flagged patients returned. "
                 "It shows patterns in past data, not causes, and it can't replace clinical judgement.")
        st.write("Details not asked here, such as the number of lab tests, are set to typical values.")