import streamlit as st
from ai_engine import ask_database
st.title("AI SQL Assistant")
question = st.text_input(
    "Ask a database question"
)
submit = st.button("Submit")

if submit:
    response = ask_database(question)

    st.write(response)