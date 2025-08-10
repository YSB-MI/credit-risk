import streamlit as st
import pandas as pd
import jobliumns
model = joblib.load("credit_model.pkl")
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("expected_columns
# Title
st.title("💳 Credit Risk Prediction App")
st.markdown("Predict whether a customer is **good** or **bad** credle Input Form
st.header("📋 Input Customer on your dataset)
checking_status = st.selectbox("Checking Account Status", ['<0', '0<=X<200', '>=200', 'no checking'])
duration = st.slider("Loan Duration (months)", 6, 72, 12)
credit_history = st.selectbox("Credit History", ['no credits/all paid', 'all paid', 'existing paid', 'delayed previously', 'critical/other existing credit'])
purpose = st.selectbox("Purpose", ['car', 'furniture/equipment', 'radio/tv', 'education', 'business', 'other'])
amount = st.number_input("Loan Amount", min_value=250, max_value=20000, step=50)
savings_status = st.selectbox("Savings Account", ['<100', '100<=X<500', '500<=X<1000', '>=1000', 'no known savings'])
employment = st.selectbox("Employment Duration", ['unemployed', '<1', '1<=X<4', '4<=X<7', '>=7'])
installment_commitment = st.slider("Installment Commitment", 1, 4, 2)
personal_status = st.selectbox("Personal Status & Sex", ['male single', 'female div/dep/mar', 'male div/sep', 'male mar/wid'])
other_parties = st.selectbox("Other Debtors/Guarantors", ['none', 'guarantor', 'co-applicant'])
residence_since = st.slider("Years at Residence", 1, 4, 2)
property_magnitude = st.selectbox("Property", ['real estate', 'building society savings', 'car', 'no known property'])
age = st.slider("Age", 18, 75, 35)
other_payment_plans = st.selectbox("Other Installment Plans", ['none', 'bank', 'stores'])
housing = st.selectbox("Housing", ['own', 'for free', 'rent'])
existing_credits = st.slider("Existing Credits", 1, 4, 1)
job = st.selectbox("Job", ['skilled', 'unskilled resident', 'highly skilled', 'unemployed'])
num_dependents = st.slider("Number of Dependents", 1, 2, 1)
own_telephone = st.selectbox("Owns Telephone?", ['yes', 'no'])
foreign_worker = st.selectbox("'no'])

# Convert input to DataFrame
input_data = pd.DataFrame([{
    "checking_status": checking_status,
    "duration": duration,
    "credit_history": credit_history,
    "purpose": purpose,
    "amount": amount,
    "savings_status": savings_status,
    "employment": employment,
    "installment_commitment": installment_commitment,
    "personal_status": personal_status,
    "other_parties": other_parties,
    "residence_since": residence_since,
    "property_magnitude": property_magnitude,
    "age": age,
    "other_payment_plans": other_payment_plans,
    "housing": housing,
    "existing_credits": existing_credits,
    "job": job,
    "num_dependents": num_dependents,
    "own_telephone"oreign_worker
}])

# One-hot encode input and align columns
input_encoded = pd.get_dummies(input_data)
input_encoded d.reindex(columns=expected_columns, fill_value=0le input
input_scaled = scaler.transform(input_encoded)

# Predict
if st.button("🔍 Predict Credit Risk"):
    prediction = model.predict(input_scaled)[0]
    prob = model.predict_proba(input_scaled)[0][prediction]
    
    if prediction == 0:
        st.success(f"✅ Customer is a **GOOD** credit risk with probability {prob:.2f}")
    else:
        st.error(f"❌ Customer is a **BAD** credit risk with probability {prob:.2f}")
