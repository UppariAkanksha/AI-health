import streamlit as st
import requests
import pandas as pd

# Page setup
st.set_page_config(page_title="AI consultant", layout="wide")

st.title("AI Powered Consultation")

# Create tabs
tab1,tab2 = st.tabs(["Consulting","Data"])

# User Inputs tab
with tab1:
    st.header("Analys the data")
    with st.form("patient Data"):
        col1,col2=st.columns(2)
        with col1:
            name=st.text_input("Enter the name")
            age=st.number_input("Age: ",1,80)
        with col2:
            weight=st.number_input("Weight ",0.0,200.0)
        his=st.text_area("Medical History")
        sym=st.text_area("Symptom :")
        sub=st.form_submit_button(" Analyze patient")
        if sub:
            with st.spinner("Analyzing the patient data"):
                dt={
                    "Name":name,
                    "Age":age,
                    "Weight":weight,
                    "history":his,
                    "symptoms":sym
                }
                res=requests.post("http://127.0.0.1:8000/predict",json=dt)
                response=res.json()
                st.markdown("AI Insights")
                st.write(response["Ai Response"])