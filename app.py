import streamlit as st 
import requests

st.set_page_config(page_title=" PASS/FAIL Predictor")
st.title("Student PASS/FAIL Predictor")
st.write("Enter the marks for 3 subjects to predict whether the student will pass or fail")
marks1=st.number_input("Subject 1 marks",min_value=0,max_value=100,value=50)
marks2=st.number_input("Subject 2 marks",min_value=0,max_value=100,value=50)
marks3=st.number_input("Subject 3 marks",min_value=0,max_value=100,value=50)
features=[marks1,marks2,marks3]

if st.button("Predict Result"):
    try:
        response=requests.post("https://fast-fastapi-model-1-5ay9.onrender.com/predict",json={"features":features})
        if response.status_code==200:
            result=response.json().get("prediction")
            if result==1:
                st.success("The student is predicted to *Pass*.")
            else:
                st.error("The student is predicted to *Fail*.")
        else:
            st.warning("Unexpected response from server.")
    except Exception as e:  
        st.error(f"Error: {e}")