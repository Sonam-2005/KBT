import streamlit as st
st.markdown("""
<style>
        .stButton > button
            {
                background-color:green;
                color:white;
                border-radius:50%;

            }




""", unsafe_allow_html=True)

st.title("Welcome to Signup Form")
Fname=st.text_input("First Name")
Mname=st.text_input("Middle Name")
Lname=st.text_input("Last Name")
age=st.text_input("Enter Your Age")
city =st.selectbox("select your city",["Delhi", "Mumbai", "Nashik", "pune"])
st.button("Submit")


