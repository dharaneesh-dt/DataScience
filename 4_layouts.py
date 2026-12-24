#columns, tabs, sidebar, expander

import streamlit as st
import pandas as pd

df = pd.DataFrame(
    {
        "Student": ["Asha", "Ben", "Chen"],
        "Maths": [78,92,65],
        "Science": [85,79,70]
    }
)

## Columns

# c1, c2, c3 = st.columns(3)
# c1.metric("Top Maths", "Ben")
# c2.metric("Top Science", "Asha")
# c3.metric("Students", 3)

## Tabs

# tab1, tab2 = st.tabs(["Maths", "Science"])

# with tab1:
#     st.write(df["Maths"])

# with tab2:
#     st.write(df["Science"])



## sidebar

# st.sidebar.title("Filters")
# subject = st.sidebar.selectbox("Subject", ["Maths", "Science"])

# st.title("Sidebar Example")
# st.write(f"Selected Subject: {subject}")


## expander

st.title("Expander")
st.write("BMI result: 22.5 (healthy range)")

with st.expander("Show the formula"):
    st.write("BMI = weight (kg) / height (m) squared")