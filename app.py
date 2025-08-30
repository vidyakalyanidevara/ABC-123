import streamlit as st
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="📘 StudyMate - PDF Q&A", layout="wide")
st.title("📘 StudyMate: AI-Powered PDF Q&A System for Students")

# Sidebar for uploading PDFs
pdf_docs = st.file_uploader("Upload your PDFs", type=["pdf"], accept_multiple_files=True)

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if pdf_docs:
    # Extract text from PDFs
    all_text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            all_text += page.extract_text()

    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_text(all_text)

    # Create embeddings and store in FAISS
    embeddings = OpenAIEmbeddings()  # requires OPENAI_API_KEY in environment
    vectorstore = FAISS.from_texts(chunks, embeddings)

    # Build retrieval-based QA chain
    llm = ChatOpenAI(model_name="gpt-4", temperature=0)
    qa_chain = ConversationalRetrievalChain.from_llm(
        llm, vectorstore.as_retriever(), return_source_documents=True
    )

    # Chat input
    user_question = st.chat_input("Ask a question about your PDFs...")

    if user_question:
        result = qa_chain({"question": user_question, "chat_history": st.session_state.chat_history})
        answer = result["answer"]
        sources = result["source_documents"]

        # Display answer
        with st.chat_message("assistant"):
            st.write(answer)

            # Show sources
            with st.expander("📑 Sources"):
                for doc in sources:
                    st.markdown(doc.page_content[:300] + "...")

        # Update chat history
        st.session_state.chat_history.append((user_question, answer))