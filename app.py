import hashlib
import os
import tempfile
from pathlib import Path

import streamlit as st
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma

APP_DIR = Path(__file__).parent
DB_DIR = APP_DIR / "chroma_db"
COLLECTION = "decisionopt_documents"

st.set_page_config(page_title="DecisionOpt | AI Document Agent", page_icon="📚", layout="wide")

st.title("📚 DecisionOpt — AI Document Decision Agent")
st.caption("Upload documents, ask questions, and get answers grounded in their contents.")

with st.sidebar:
    st.header("⚙️ Model settings")
    llm_model = st.text_input("Ollama chat model", value="llama3.2")
    embedding_model = st.text_input("Ollama embedding model", value="nomic-embed-text")
    st.markdown("---")
    st.info("Start Ollama locally before using this app. Models are downloaded once and run on your machine.")
    if st.button("🗑️ Clear indexed documents", use_container_width=True):
        try:
            client_store = Chroma(
                collection_name=COLLECTION,
                persist_directory=str(DB_DIR),
                embedding_function=OllamaEmbeddings(model=embedding_model),
            )
            client_store.delete_collection()
            st.session_state.pop("indexed", None)
            st.success("Document collection cleared.")
        except Exception as exc:
            st.warning(f"Nothing to clear, or database is unavailable: {exc}")

uploaded = st.file_uploader(
    "Upload PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True,
)

def extract_file(uploaded_file):
    raw = uploaded_file.getvalue()
    name = uploaded_file.name
    docs = []
    if name.lower().endswith(".pdf"):
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp.write(raw)
            temp_path = tmp.name
        try:
            reader = PdfReader(temp_path)
            for page_no, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                if text.strip():
                    docs.append(Document(
                        page_content=text,
                        metadata={"source": name, "page": page_no}
                    ))
        finally:
            os.unlink(temp_path)
    else:
        text = raw.decode("utf-8", errors="ignore")
        if text.strip():
            docs.append(Document(page_content=text, metadata={"source": name, "page": 1}))
    return docs

if uploaded and st.button("📥 Index uploaded documents", type="primary"):
    with st.spinner("Reading, splitting, and indexing your documents..."):
        try:
            all_docs = []
            for file in uploaded:
                all_docs.extend(extract_file(file))

            if not all_docs:
                st.error("No readable text found. If this is a scanned PDF, run OCR first.")
            else:
                splitter = RecursiveCharacterTextSplitter(
                    chunk_size=1000,
                    chunk_overlap=150,
                    separators=["\n\n", "\n", ". ", " ", ""],
                )
                chunks = splitter.split_documents(all_docs)

                embeddings = OllamaEmbeddings(model=embedding_model)
                # Replace the previous collection so each indexing run is predictable.
                try:
                    old_store = Chroma(
                        collection_name=COLLECTION,
                        persist_directory=str(DB_DIR),
                        embedding_function=embeddings,
                    )
                    old_store.delete_collection()
                except Exception:
                    pass

                Chroma.from_documents(
                    documents=chunks,
                    embedding=embeddings,
                    collection_name=COLLECTION,
                    persist_directory=str(DB_DIR),
                )
                st.session_state["indexed"] = True
                st.session_state["doc_count"] = len(all_docs)
                st.session_state["chunk_count"] = len(chunks)
                st.success(f"Indexed {len(all_docs)} document sections into {len(chunks)} searchable chunks.")
        except Exception as exc:
            st.error(f"Indexing failed: {exc}")
            st.info("Check that Ollama is running and both Ollama models have been downloaded.")

if st.session_state.get("indexed"):
    st.success(
        f"Ready to answer questions · {st.session_state['doc_count']} sections · "
        f"{st.session_state['chunk_count']} chunks"
    )

st.subheader("💬 Ask your documents")
question = st.text_input(
    "Your question",
    placeholder="What are the main requirements, risks, or recommendations in these documents?"
)
top_k = st.slider("Number of relevant passages to retrieve", min_value=1, max_value=8, value=4)

if st.button("Generate answer", type="primary", disabled=not bool(question.strip())):
    try:
        embeddings = OllamaEmbeddings(model=embedding_model)
        vectorstore = Chroma(
            collection_name=COLLECTION,
            persist_directory=str(DB_DIR),
            embedding_function=embeddings,
        )
        matches = vectorstore.similarity_search(question, k=top_k)

        if not matches:
            st.warning("No indexed passages found. Upload and index documents first.")
        else:
            context = "\n\n".join(
                f"[Source: {doc.metadata.get('source', 'Unknown')}, "
                f"page: {doc.metadata.get('page', 'N/A')}]\n{doc.page_content}"
                for doc in matches
            )
            prompt = ChatPromptTemplate.from_messages([
                ("system",
                 "You are DecisionOpt, a careful document analysis assistant. "
                 "Answer using only the supplied context. If the context does not contain "
                 "the answer, clearly say you cannot find it in the uploaded documents. "
                 "Do not invent facts. Give concise, structured answers and mention relevant sources."),
                ("human", "Question: {question}\n\nDocument context:\n{context}")
            ])
            model = ChatOllama(model=llm_model, temperature=0)
            chain = prompt | model

            with st.spinner("Searching documents and generating an answer..."):
                response = chain.invoke({"question": question, "context": context})

            st.markdown("### Answer")
            st.write(response.content)

            with st.expander("View retrieved source passages"):
                for i, doc in enumerate(matches, start=1):
                    st.markdown(
                        f"**{i}. {doc.metadata.get('source', 'Unknown')} "
                        f"— page {doc.metadata.get('page', 'N/A')}**"
                    )
                    st.write(doc.page_content)
                    st.divider()
    except Exception as exc:
        st.error(f"Could not generate an answer: {exc}")
        st.info("Make sure the documents are indexed and Ollama is running with the selected models.")
