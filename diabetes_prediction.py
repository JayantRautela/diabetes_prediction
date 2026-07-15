import pandas as pd
import joblib
import streamlit as st

def main():
  html_temp = """<h1>Diabetes Prediction</h1>"""

  model = joblib.load("tree_model.pkl")

  st.markdown(html_temp, unsafe_allow_html=True)
  st.markdown("This app will help you to predict whether you have diabetes or not")

  p1 = st.number_input("Enter your age ", 18, 80, step=1)

  s1 = st.selectbox("Select Gender", ("Male", "Female"))
  if s1 == "Male":
    p2 = 0
  else:
    p2 = 1

  p3 = st.number_input("Enter your BMI ", 17.0, 42.0, step=1.1)
  p4 = st.number_input("Enter your Glucose ", 70.0, 220.0, step=1.1)
  p5 = st.number_input("Enter your Blood Pressure ", 70.0, 220.0, step=1.1)
  p6 = st.number_input("Enter your Cholesterol ", 120.0, 320.0, step=1.1)
  p7 = st.number_input("Enter your Insulin ", 15.0, 300.0, step=1.1)
  p8 = st.number_input("Enter your Hba1c ", 4.5, 11.5, step=1.1)


  s2 = st.selectbox("Physical Activity", ("High", "Low", "Moderate"))
  if s2 == "High":
    p9 = 0
  elif s2 == "Low":
    p9 = 1
  else:
    p9 = 2

  s3 = st.selectbox("Smoking Status", ("Current", "Never", "Former"))
  if s3 == "Current":
    p10 = 0
  elif s2 == "Never":
    p10 = 1
  else:
    p10 = 2

  s4 = st.selectbox("Family Diabetes History", ("Yes", "No"))
  if s4 == "Yes":
    p11 = 0
  else:
    p11 = 1

  new_data = pd.DataFrame({
    'Age': p1, 
    'Gender': p2, 
    'BMI': p3, 
    'Glucose': p4, 
    'Blood_Pressure': p5,
    'Cholesterol': p6, 
    'Insulin': p7, 
    'HbA1c': p8, 
    'Smoking_Status': p10,
    'Physical_Activity': p9, 
    'Family_History': p11
  }, index=[0])

  if st.button("Predict"):
    pred = model.predict(new_data)
    
    if pred[0] == 0:
      st.error("You have diabetes")
    else:
      st.success("You don't have diabetes")

if __name__ == '__main__':
  main()