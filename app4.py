import streamlit as st
st.title("simple chatbox")

Question=st.text_input("As Me Anything")
if st.button("send"):
    st.write("Question", Question)
    st.write("chatbot is on the process i will reply soon")