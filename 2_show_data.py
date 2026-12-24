import streamlit as st
import pandas as pd


# st.header("My name is Bappy")
# st.subheader("I am an AI Engineer")

# st.markdown("**bold** and *italic*")
# st.caption("Small Note")

# st.code("print('Hello World')",language="python")




df = pd.DataFrame(
    {
        "Student": ["Asha", "Ben", "Chen"],
        "Maths": [78,92,65],
        "Science": [85,79,70]
    }
)

st.dataframe(df)
st.table(df)

metric = df["Maths"].mean()

st.metric("Maths average", f"{df['Maths'].mean():.2f}", delta="-2.5")