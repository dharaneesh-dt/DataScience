import streamlit as st

st.title("Status messages")

st.success("Success: everything worked!")
st.info("Info: a friendly tip.")
st.warning("Warning: be careful.")
st.error("Error: something went wrong.")

st.divider()
st.subheader("Use them to react to the user")

score = st.slider("Your exam score", 0, 100, 60)

if score >= 80:
    st.success("Excellent work! 🔥")
elif score >= 50:
    st.info("Good, you passed.")
elif score >= 35:
    st.warning("Close! Revise a little more.")
else:
    st.error("Needs more practice.")