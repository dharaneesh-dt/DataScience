import streamlit as st
import pandas as pd


df = pd.DataFrame(
    {
        "Student": ["Asha", "Ben", "Chen"],
        "Maths": [78,92,65],
        "Science": [85,79,70]
    }
)


data = df.set_index("Student")

st.title("Bar Chart")
st.bar_chart(data)

st.subheader("Line Chart")
st.line_chart(df[["Maths", "Science"]])

st.subheader("Area Chart")
st.area_chart(data)