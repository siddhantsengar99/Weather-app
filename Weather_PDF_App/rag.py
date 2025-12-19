from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
import streamlit as st


@st.cache_resource
def load_pdf():
    print("Loading PDF...")
    loader = PyPDFLoader("data/Climate_change.pdf")
    docs = loader.load()
    print(f"Loaded {len(docs)} pages from PDF")
    
    print("Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    print("Creating vector database...")
    vectordb = FAISS.from_documents(docs, embeddings)
    print("PDF loaded successfully!")
    
    return vectordb

def get_pdf_answer(query):
    try:
        print(f"Processing query: {query}")
        vectordb = load_pdf()
        
        print("Searching PDF...")
        docs = vectordb.similarity_search(query, k=2)
        print(f"Found {len(docs)} relevant documents")
        
        context = "\n".join([doc.page_content for doc in docs])
        
        print("Generating answer with OpenAI...")
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, max_tokens=500)
        prompt = f"Answer this question based on the context below:\n\nContext: {context}\n\nQuestion: {query}"
        answer = llm.invoke(prompt).content
        
        print("Answer generated successfully!")
        return answer
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        print(error_msg)
        return error_msg
