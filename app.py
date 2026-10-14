import streamlit as st
from chatbot import get_answer

st.title("Study Buddy")
st.write("Ask any type of Math,Engish or Science questions")

def show_response(data):
    st.write(f"**Subject:** {data['subject']}")
    st.write(data["answer"])
    st.info(f"**Summary:** {data['summary']}")
    st.write("**Keywords:** " + ", ".join(data["keywords"]))
    with st.expander("Structured output (Pydantic)"):
        st.json(data)

if "messages" not in st.session_state:
    st.session_state.messages=[]


if st.sidebar.button("Clear Chat"):
    st.session_state.messages=[]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"]=="user":
            st.write(msg["content"])
        else:
            show_response(msg["content"])

questions=st.chat_input("Type your question here...")

if questions:
    st.session_state.messages.append({"role":"user", "content":questions})
    with st.chat_message("user"):
        st.write(questions)
 
    with st.chat_message("assistant"):
        data=get_answer(questions).model_dump()
        show_response(data)
 
    st.session_state.messages.append({"role":"assistant","content":data})