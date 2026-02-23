import streamlit as st
st.title("Welcome to basic streamlit app")
age =st.slider("Select Your age",1,100)
city =st.selectbox("select your city",["Delhi", "Mumbai", "Nashik", "pune"])


if st.button("show"):
    st.write("age",age)
    st.write("city",city)
