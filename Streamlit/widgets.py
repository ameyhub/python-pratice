import streamlit as st

st.title("Streamlit Text Input")
name = st.text_input("Enter your name")

if name:
    st.write(f"Hello {name}, nice to met you!")

age = st.slider("Select your age: ", 0, 100, 25)

st.write(f"Your age is {age}. ")

options = ["python", "Java", "C++", "Javascript", "Typescript"]
choice = st.selectbox("Choose your fav programming language", options)
st.write(f"You selected {choice}")

if name:
    st.write(f"Hello, {name}")