import streamlit as st

st.title("Attempt at Model Deployment")
st.header("Streamlit Newbie")
st.text("My first streamlit app")

value = st.slider('select value', 0, 100, 50)
st.write("Enter your age below")
age = st.number_input("Age", 0, 70, 28)
st.write("Enter your name below")
name = st.text_input("Name", "Enter name" )

if st.button("Submit"):
    st.write(f"Name: {name}")
    st.write(f"Age {age}")

