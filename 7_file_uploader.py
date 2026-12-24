import streamlit as st
import pandas as pd

st.title("📂 CSV uploader")


sample = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Sales": [120, 150, 90, 200, 170],
    "Profit": [30, 45, 20, 60, 50],
})

st.download_button("⬇️ Download a sample CSV to practise",
                   sample.to_csv(index=False), "sample_sales.csv", "text/csv")

file = st.file_uploader("Choose a CSV file", type="csv")


data = None
if file is not None:                        # always check for None first!
    data = pd.read_csv(file)
elif st.checkbox("Use the sample data instead"):
    data = sample

if data is None:
    st.info("Upload a file, or tick the box above.")
    st.stop()

st.write(f"Rows: {len(data)}, Columns: {len(data.columns)}")
st.dataframe(data)

numeric = data.select_dtypes("number")
if not numeric.empty:
    st.line_chart(numeric)