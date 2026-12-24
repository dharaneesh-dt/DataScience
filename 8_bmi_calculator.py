import streamlit as st

st.title("⚖️ BMI Calculator")

name   = st.text_input("Your name")
weight = st.number_input("Weight (kg)", 20.0, 200.0, 60.0)
height = st.number_input("Height (cm)", 100.0, 220.0, 165.0)

if st.button("Calculate"):
    bmi = weight / (height / 100) ** 2
    st.metric(f"{name or 'Your'} BMI", f"{bmi:.1f}")
    if bmi < 18.5:
        st.info("Underweight")
    elif bmi < 25:
        st.success("Healthy range")
    elif bmi < 30:
        st.warning("Overweight")
    else:
        st.error("Obese range")