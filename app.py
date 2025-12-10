from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import rag_engine
import os

st.set_page_config(page_title="RAG Bot", layout="wide")

# Custom CSS to enforce "no emoji" and clean look
st.markdown("""
<style>
    .reportview-container {
        background: #ffffff;
    }
    .sidebar .sidebar-content {
        background: #f0f2f6;
    }
    h1, h2, h3 {
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        color: #333;
    }
    .stButton>button {
        color: white;
        background-color: #007bff;
        border: none;
        border-radius: 4px;
    }
    .stTextInput>div>div>input {
        border-radius: 4px;
    }
</style>
""", unsafe_allow_html=True)

st.title("Document QA Bot")
st.markdown("Upload PDF or DOCX files and ask questions. Powered by Google Gemini API.")


with st.sidebar:
    st.header("Document Upload")
    uploaded_files = st.file_uploader("Upload your documents", type=['pdf', 'docx'], accept_multiple_files=True)
    
    if st.button("Process Documents"):
        if uploaded_files:
            with st.spinner("Processing documents... This may take a moment."):
                try:
                    documents = rag_engine.load_documents(uploaded_files)
                    rag_engine.setup_vector_store(documents)
                    st.success(f"Processed {len(documents)} chunks from {len(uploaded_files)} files.")
                except Exception as e:
                    st.error(f"Error processing documents: {e}")
        else:
            st.warning("Please upload at least one file.")

# Main chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about your documents"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = rag_engine.answer_question(prompt)
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"An error occurred: {e}")
