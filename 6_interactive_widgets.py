import streamlit as st

st.title("🎛️ Widgets")

name = st.text_input("Name", "Asha")
age = st.number_input("Age", 5, 100, 18)
happy = st.slider("Happiness", 0, 10, 7)
food = st.selectbox("Favourite food", ["Pizza", "Biryani", "Burger"])
hobbies = st.multiselect("Hobbies", ["Coding", "Music", "Football"], default=["Coding"])
level = st.radio("Python level", ["Beginner", "Intermediate", "Pro"], horizontal=True)
coffee = st.checkbox("I like coffee")
dark = st.toggle("Dark mode lover")
birthday = st.date_input("Birthday")
colour = st.color_picker("Favourite colour", "#FF4B4B")


if st.button("Say hello"):
    st.write("Hello!")