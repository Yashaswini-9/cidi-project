import streamlit as st
import requests
st.title("Student Pass/Fail Prediction")
st.write("Enter the marks for 3 subjects to predict whether the student will pass or fail.")

mark1 = st.number_input("Maths Marks", min_value=0, max_value=100, value=50)
mark2 = st.number_input("Science Marks", min_value=0, max_value=100, value=50)
mark3 = st.number_input("English Marks", min_value=0, max_value=100, value=50)
features = [mark1, mark2, mark3]


if st.button("Button"):
    response = requests.post('http://127.0.0.1:8000/predict', json={'features': features})
    if response.status_code == 200:
        prediction = response.json().get('prediction')
        st.write("The model prediction:", 'pass' if prediction == 1 else 'fail')

    else:
        print("Prediction errror")
