# app.py
import streamlit as st

from station import start

st.title("Ask Tern Rock")
st.caption("Answers come from the volunteer handbook.")

# Streamlit runs this whole file again on every click. session_state is what it keeps.
if "chat" not in st.session_state:
    st.session_state.chat = start()
chat = st.session_state.chat

for turn in chat.turns:
    st.chat_message("user").write(turn.question)
    st.chat_message("assistant").write(turn.answer)

question = st.chat_input("Ask about the station")
if question:
    st.chat_message("user").write(question)
    with st.spinner("Looking it up"):
        turn = chat.ask(question)
    st.chat_message("assistant").write(turn.answer)
    with st.expander("What it looked up"):
        st.write(turn.calls or "nothing")

st.sidebar.write(repr(chat))
if st.sidebar.button("Start over"):
    del st.session_state.chat
    st.rerun()
