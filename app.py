import streamlit as st
import pickle
import pandas as pd

# Load model

with open("Log_reg1.pkl", "rb") as f:
    model = pickle.load(f)

st.title('Ev user Risk analysis')

st.write('Predicting Financial Risk of EV Users using Machine Learning ')


# Inputs
Age = st.number_input('Enter age ', step=1)

Battery_Capacity_kWh = st.number_input('Battery_Capacity_kWh')

Charging_Sessions_Per_Month = st.number_input('Charging_Sessions_Per_Month', step=1)

Avg_Charge_Cost = st.number_input('Avg_Charge_Cost')

Distance_Travelled_Per_Month = st.number_input('Distance_Travelled_Per_Month', step=1)


Missed_Payments_Last_6M = st.number_input('Missed_Payments_Last_6M',step=1)

Tenure_Months= st.number_input('Tenure_Months',step=1)

App_Usage_Score = st.number_input('App_Usage_Score',step=1)


Charging_Time_Minutes = st.number_input('Charging_Time_Minutes')

Charging_Efficiency_Index = st.number_input('Charging_Efficiency_Index')



Loan_Taken = st.selectbox('Loan_Taken',[0,1])

City_Tier = st.selectbox('City_Tier', ['Tier1','Tier2','Tier3','Tier4','Tier5'])

EV_Type = st.selectbox('EV_Type',
    ['2KW','3KW','4KW','5KW'])

Income_Level = st.selectbox('Income_Level',
    ['Medium','Low','High'])

Charging_Location_Type = st.selectbox('Charging_Location_Type',
    ['Highway','Public','Private'])


Charger_Working_Status = st.selectbox('Charger_Working_Status',
    ['Working','Not_Working'])


# Create dataframe
input_data = pd.DataFrame([{
    'City_Tier':City_Tier,
    'EV_Type':EV_Type,
    'Income_Level':Income_Level, 
    'Charging_Location_Type':Charging_Location_Type,
    'Charger_Working_Status':Charger_Working_Status,
    'Age':Age, 
    'Battery_Capacity_kWh':Battery_Capacity_kWh, 
    'Charging_Sessions_Per_Month':Charging_Sessions_Per_Month,
    'Avg_Charge_Cost':Avg_Charge_Cost, 
    'Distance_Travelled_Per_Month':Distance_Travelled_Per_Month, 
    'Loan_Taken':Loan_Taken,
    'Missed_Payments_Last_6M':Missed_Payments_Last_6M, 
    'Tenure_Months':Tenure_Months, 
    'App_Usage_Score':App_Usage_Score,
    'Charging_Time_Minutes':Charging_Time_Minutes, 
    'Charging_Efficiency_Index':Charging_Efficiency_Index


}])


# Prediction
if st.button('Predict'):
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.subheader('Prediction Result')

    if prediction == 1:
        st.success("No risk")
    else:
        st.error("High Risk")

    st.write(f"Risk Probability : {probability:.2%}")