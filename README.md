
# DecisionOpt – AI Document Decision Agent

An AI-powered document question-answering application built using **Retrieval-Augmented Generation (RAG)**, Python, Streamlit, LangChain, ChromaDB, and Ollama.

DecisionOpt allows users to upload PDF and TXT documents, extract and index their content, and ask natural-language questions. It retrieves relevant information from the uploaded documents and uses a locally running Large Language Model (LLM) to generate context-aware answers.

The application runs locally using Ollama, allowing users to experiment with document-based AI without depending on cloud-hosted LLM APIs.

---

## Project Overview

| Category | Details |
|---|---|
| Project Name | DecisionOpt – AI Document Decision Agent |
| Project Type | Generative AI / RAG Application |
| Programming Language | Python |
| User Interface | Streamlit |
| AI Architecture | Retrieval-Augmented Generation (RAG) |
| LLM Runtime | Ollama |
| Chat Model | llama3.2 |
| Embedding Model | nomic-embed-text |
| Vector Database | ChromaDB |
| Document Processing | PyPDF |
| Framework | LangChain |

---

## Problem Statement

Finding relevant information in lengthy documents can be time-consuming, particularly when users need answers to specific questions.

Traditional document reading requires manually searching through pages and identifying relevant information.

DecisionOpt addresses this problem by combining document processing, semantic search, and locally running language models to provide a conversational interface for querying uploaded documents.

---

## Key Features

- **Document Upload:** Upload PDF and TXT files through the Streamlit interface.
- **Text Extraction:** Extract textual content from uploaded PDF documents using PyPDF.
- **Text Chunking:** Split extracted content into smaller chunks for efficient retrieval.
- **Vector Embeddings:** Convert document chunks into numerical embeddings using Ollama.
- **Vector Storage:** Store and retrieve document embeddings using ChromaDB.
- **Semantic Search:** Retrieve relevant document passages based on user questions.
- **AI-Powered Answers:** Generate context-aware responses using the Ollama language model.
- **Source Inspection:** Expand retrieved passages to inspect source text and page information where available.
- **Local Execution:** Run the application using locally hosted AI models through Ollama.

---

## How It Works – RAG Architecture

DecisionOpt follows a Retrieval-Augmented Generation workflow.

### Document Indexing

1. User uploads PDF or TXT documents.
2. The application extracts the document text.
3. LangChain text splitters divide the text into smaller chunks.
4. Ollama embedding model converts chunks into vector embeddings.
5. ChromaDB stores the embeddings and associated document information.

### Question Answering

1. User enters a natural-language question.
2. The question is converted into an embedding.
3. ChromaDB retrieves relevant document chunks through similarity search.
4. Retrieved passages are passed to the language model as context.
5. Ollama generates an answer based on the retrieved information.
6. The application displays the answer and retrieved passages for inspection.

### RAG Workflow

```text
       DOCUMENT UPLOAD
              |
              v
      PDF / TXT FILES
              |
              v
       TEXT EXTRACTION
              |
              v
        TEXT CHUNKING
              |
              v
     OLLAMA EMBEDDINGS
              |
              v
       CHROMADB VECTOR
           STORAGE
              |
              v
       USER QUESTION
              |
              v
      SEMANTIC RETRIEVAL
              |
              v
     RELEVANT DOCUMENT
          CONTEXT
              |
              v
       OLLAMA LLM
        (llama3.2)
              |
              v
       AI-GENERATED
           ANSWER
```

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| LangChain | Text splitting and prompt pipeline |
| Ollama | Local LLM and embedding model execution |
| llama3.2 | Natural-language answer generation |
| nomic-embed-text | Document and query embeddings |
| ChromaDB | Vector storage and similarity retrieval |
| PyPDF | PDF text extraction |
| Git & GitHub | Version control and source code hosting |

---

## Prerequisites

Install the following before running the application:

- Python 3.11 or Python 3.12.
- Ollama.
- Git.
- Visual Studio Code or another Python IDE.

Download Ollama:

https://ollama.com/download

Verify Python installation:

```powershell
python --version
```

Verify Ollama installation:

```powershell
ollama --version
```

---

## Installation and Setup

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Krithikadp759/DecisionOpt-AI-Document-Agent.git
```

### Step 2: Navigate to the Project Directory

```powershell
cd DecisionOpt-AI-Document-Agent
```

### Step 3: Create a Virtual Environment

Python 3.11:

```powershell
py -3.11 -m venv .venv
```

### Step 4: Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 5: Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### Step 6: Install Dependencies

```powershell
pip install -r requirements.txt
```

---

## Download Required AI Models

DecisionOpt uses Ollama to run the language model and embedding model locally.

Download the default chat model:

```powershell
ollama pull llama3.2
```

Download the embedding model:

```powershell
ollama pull nomic-embed-text
```

Verify the downloaded models:

```powershell
ollama list
```

Keep the Ollama service running while using the application.

If Ollama is not already running, start it in a separate terminal:

```powershell
ollama serve
```

---

## Run the Application

Start the Streamlit application:

```powershell
streamlit run app.py
```

Open the local URL displayed in the terminal.

Usually:

http://localhost:8501

---

## How to Use DecisionOpt

1. Launch the Streamlit application.
2. Upload one or more PDF or TXT documents.
3. Click **Index uploaded documents**.
4. Wait for the document indexing process to complete.
5. Enter a question related to the uploaded documents.
6. Click **Generate answer**.
7. Review the generated answer.
8. Expand the retrieved passages to inspect the supporting document content and page information where available.

---

## Important Implementation Notes

- The starter version replaces the previously indexed collection when a new batch of documents is indexed.
- Text-based PDFs are supported directly.
- Scanned or image-only PDFs require OCR before their contents can be indexed.
- The default chat model is `llama3.2`.
- The default embedding model is `nomic-embed-text`.
- Models can be changed through the application sidebar where supported.
- Response speed depends on available system RAM, CPU, and GPU resources.

---

## Privacy and Security

DecisionOpt is designed for local execution using Ollama.

However, local execution alone does not guarantee complete data security.

- Documents are processed by the local application and configured local models.
- Avoid exposing the Streamlit application to public networks without appropriate security controls.
- Do not upload confidential documents to public deployments without authentication and suitable data protection measures.
- Review storage and logging configurations before using sensitive documents.

---

## Future Enhancements

- Add support for DOCX and additional document formats.
- Implement OCR for scanned PDF documents.
- Add persistent document collections.
- Support multiple document collections and document management.
- Improve source citations and answer traceability.
- Add conversation history and chat memory.
- Introduce hybrid search using keyword and semantic retrieval.
- Add evaluation metrics for retrieval quality and answer accuracy.
- Improve error handling and model availability checks.
- Add automated tests for document processing and retrieval.

---

## Skills Demonstrated

This project demonstrates practical exposure to:

- Python Application Development.
- Generative AI and Large Language Models.
- Retrieval-Augmented Generation (RAG).
- Natural Language Processing fundamentals.
- Semantic Search and Vector Embeddings.
- Vector Databases using ChromaDB.
- LangChain Framework.
- Local LLM Integration using Ollama.
- PDF Processing and Text Extraction.
- Streamlit Application Development.
- Prompt Engineering Fundamentals.

---

## Author

**Krithika D P**

- GitHub: https://github.com/Krithikadp759
- LinkedIn: https://www.linkedin.com/in/krithika-d-p-850123257/

**Project Repository:**  
https://github.com/Krithikadp759/DecisionOpt-AI-Document-Agent

---

## Project Purpose

DecisionOpt was developed as a practical Generative AI project to explore how Retrieval-Augmented Generation can connect private document collections with Large Language Models.

It demonstrates the integration of document processing, vector embeddings, semantic retrieval, and local LLM-based question answering in a single application.

