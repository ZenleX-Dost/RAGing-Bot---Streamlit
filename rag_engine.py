import os
from typing import List
import tempfile
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file in the same directory as this script
env_path = Path(__file__).parent / '.env'

# Always try manual load first as it's more reliable
if env_path.exists():
    try:
        with open(env_path, 'r', encoding='utf-8-sig') as f:  # utf-8-sig handles BOM
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip().strip('"').strip("'")
                    os.environ[key] = value
    except Exception as e:
        pass

# Fallback to load_dotenv if manual load didn't work
if "GOOGLE_API_KEY" not in os.environ:
    load_dotenv(dotenv_path=env_path, override=True)

# Get API key from environment variable
if "GOOGLE_API_KEY" not in os.environ:
    raise ValueError(f"GOOGLE_API_KEY not found in environment variables. Please check your .env file at: {env_path}")

# Global variables to hold the vector store and LLM to avoid reloading
vector_store = None
llm = None

def load_documents(files) -> List:
    """
    Loads PDF and DOCX files and splits them into chunks.
    """
    documents = []
    for file in files:
        file_extension = os.path.splitext(file.name)[1].lower()
        
        # Save uploaded file to a temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as temp_file:
            temp_file.write(file.read())
            temp_file_path = temp_file.name

        try:
            if file_extension == ".pdf":
                loader = PyPDFLoader(temp_file_path)
                documents.extend(loader.load())
            elif file_extension == ".docx":
                loader = Docx2txtLoader(temp_file_path)
                documents.extend(loader.load())
        finally:
            # Clean up the temporary file
            os.remove(temp_file_path)
            
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    return text_splitter.split_documents(documents)

def setup_vector_store(documents):
    """
    Creates a FAISS vector store from the documents using HuggingFace embeddings.
    """
    global vector_store
    # Use a high-performance embedding model (CPU is fine for embeddings)
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_store = FAISS.from_documents(documents, embeddings)
    return vector_store

def get_llm():
    """
    Initializes the Gemini LLM.
    """
    global llm
    if llm is None:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7
        )
    return llm

def answer_question(question: str) -> str:
    """
    Answers a question using the vector store and LLM.
    """
    if vector_store is None:
        return "Please process documents first."
    
    # Retrieve relevant documents directly from vector store
    docs = vector_store.similarity_search(question, k=3)
    
    # Format context from retrieved documents
    context = "\n\n".join([doc.page_content for doc in docs])
    
    # Create prompt
    prompt = f"""Use the following pieces of context to answer the question at the end. 
If you don't know the answer, just say that you don't know, don't try to make up an answer. 
Keep the answer concise.

Context: {context}

Question: {question}

Answer:"""
    
    # Get LLM response
    llm_instance = get_llm()
    response = llm_instance.invoke(prompt)
    
    return response.content
