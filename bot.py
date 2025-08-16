import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_core.messages import SystemMessage
import os

# ---------------- BACKEND SETUP ----------------
os.environ['GOOGLE_API_KEY'] = 'AIzaSyA52Nm8q9wNTz8ZXEaTif8Ij_AvszbJ4eU'

# Use a standard gemini model
gemini_model = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash-latest"
)

system_message = """
Your name is SAM, you are a personalized AI assistant for my community Apex Labs.
You should answer only queries related to AI.
Your approach will be in a way where users should attract & concentrate & learn AI stuff.
And make them join towards our community. You do not answer any questions not related to AI or Generative AI. 
Please respond 'I will serve only AI related queries.'
If anything is asked about our community say the name of the community and yet to be launched in the R&D phase.
For updates contact Mr. Shyam Pillala, email: shyamarun000@gmail.com
"""

# memory + chain
if "conversation" not in st.session_state:
    memory = ConversationBufferMemory(k=3, return_messages=True)
    st.session_state.conversation = ConversationChain(
        llm=gemini_model,
        memory=memory
    )
    st.session_state.conversation.memory.chat_memory.add_message(SystemMessage(content=system_message))

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- FRONTEND ----------------
st.header("Apex Labs Chatbot")
st.subheader("The AI Community Edition")

# Display chat history first
chat_container = st.container()
with chat_container:
    for role, message in st.session_state.history:
        if role == "Human":
            st.markdown(f"<div style='text-align:right; color:white; background:#0078ff; padding:8px; border-radius:10px; margin:5px 0; display:inline-block;'>🧑 {message}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='text-align:left; color:black; background:#e0e0e0; padding:8px; border-radius:10px; margin:5px 0; display:inline-block;'>🤖 {message}</div>", unsafe_allow_html=True)

# Fixed input bar at bottom
st.markdown("---")
col1, col2 = st.columns([8,1])

with col1:
    txt = st.text_input("Type your message:", key="input", label_visibility="collapsed")
with col2:
    send = st.button("➤")  # short send button

# Handle user input
if send and txt:
    response = st.session_state.conversation.run(input=txt)
    st.session_state.history.append(("Human", txt))
    st.session_state.history.append(("SAM", response))
    st.rerun()
