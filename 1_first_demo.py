import streamlit as st # Bring in the library; st is a short nickname
import pandas as pd

st.title("Hello Guys!😊") # Big heading
name = st.text_input("Enter Your Name") #Text box that returns what the user typed
st.write("welcome", name) #Shows almost anything

