import streamlit as st
st.title("Basic Calculator")

num1=int(st.number_input("Enter your first number",step=1, format="%d"))
num2=int(st.number_input("enter your second number",step=1, format="%d"))
operation =st.selectbox("choose Op",["add", "sub","mul","div"])
if st.button("calclutor"):
    if operation == "add":
        st.write(num1+num2)

    elif operation == "sub":
        st.write(num1-num2)
        
    elif operation == "mul":
        st.write(num1*num2)

    elif operation == "div":
        if num2!=0:
            st.write(num1/num2)
        else:
            st.write("cannot divide by zero")