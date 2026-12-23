
# DecisionOpt – AI Document Decision Agent

An AI-powered document analysis and question-answering application built using **Python, Streamlit, Retrieval-Augmented Generation (RAG), LangChain, Ollama, and ChromaDB**.

DecisionOpt allows users to upload PDF and TXT documents, index their content, and ask questions in natural language. It retrieves relevant passages from the uploaded documents and uses a locally running Large Language Model (LLM) to generate context-aware answers.

The application uses locally hosted AI models through Ollama, avoiding dependence on cloud-hosted LLM APIs for its core question-answering workflow.

---

## Project Overview

| Category | Details |
|---|---|
| Project Name | DecisionOpt – AI Document Decision Agent |
| Project Type | Generative AI / RAG Application |
| Programming Language | Python |
| Frontend | Streamlit |
| AI Architecture | Retrieval-Augmented Generation (RAG) |
| LLM Framework | LangChain |
| LLM Runtime | Ollama |
| Chat Model | llama3.2 |
| Embedding Model | nomic-embed-text |
| Vector Database | ChromaDB |
| Document Processing | PyPDF |

---

## Problem Statement

Finding specific information in lengthy documents can be time-consuming. Users often need to read multiple pages manually to locate relevant details.

DecisionOpt addresses this challenge by combining document processing, semantic search, vector embeddings, and Large Language Models.

Instead of manually searching through documents, users can ask questions and receive answers generated using relevant passages retrieved from their uploaded files.

---

## Key Features

- **Multiple Document Uploads:** Upload PDF and TXT documents through an interactive Streamlit interface.
- **PDF Text Extraction:** Extract text page by page using PyPDF.
- **Document Chunking:** Split extracted content into smaller chunks for efficient retrieval.
- **Vector Embeddings:** Generate document embeddings using Ollama's `nomic-embed-text` model.
- **Vector Database:** Store document embeddings and metadata in ChromaDB.
- **Semantic Search:** Retrieve relevant document passages based on natural-language questions.
- **AI-Powered Question Answering:** Generate context-aware answers using the `llama3.2` model.
- **Source Inspection:** View retrieved document passages with their source filenames and page information.
- **Local AI Execution:** Run the language and embedding models locally through Ollama.
- **Document Management:** Clear the currently indexed document collection through the application interface.

---

## How It Works – RAG Architecture

DecisionOpt follows a Retrieval-Augmented Generation workflow.

### 1. Document Processing and Indexing

1. Users upload PDF or TXT files.
2. PDF documents are processed page by page using PyPDF.
3. Extracted text is divided into smaller chunks using LangChain's RecursiveCharacterTextSplitter.
4. Ollama generates vector embeddings for the document chunks.
5. ChromaDB stores the embeddings along with document metadata.

### 2. Question Answering

1. Users enter a question in natural language.
2. The application converts the question into an embedding.
3. ChromaDB performs similarity search to retrieve relevant passages.
4. The retrieved passages are added to the LLM prompt as context.
5. Ollama's `llama3.2` model generates an answer using the supplied context.
6. The application displays the answer and provides access to the retrieved source passages.

### RAG Workflow

```text
       PDF / TXT DOCUMENTS
                |
                v
         TEXT EXTRACTION
                |
                v
          TEXT CHUNKING
       (1000 characters)
       (150 overlap)
                |
                v
       OLLAMA EMBEDDINGS
       (nomic-embed-text)
                |
                v
       CHROMADB VECTOR STORE
                |
                |
        USER QUESTION
                |
                v
       QUESTION EMBEDDING
                |
                v
        SEMANTIC SEARCH
                |
                v
      RELEVANT DOCUMENT
          PASSAGES
                |
                v
        LANGCHAIN PROMPT
                |
                v
       OLLAMA CHAT MODEL
           (llama3.2)
                |
                v
       CONTEXTUAL ANSWER
                |
                v
       SOURCE PASSAGES
          DISPLAYED
```

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| LangChain Core | Prompt templates and document handling |
| LangChain Text Splitters | Document chunking |
| LangChain Ollama | Integration with locally hosted LLMs and embeddings |
| LangChain Chroma | Vector database integration |
| Ollama | Local AI model execution |
| llama3.2 | Natural-language answer generation |
| nomic-embed-text | Text embedding generation |
| ChromaDB | Vector storage and similarity search |
| PyPDF | PDF text extraction |
| Git & GitHub | Version control |

---

## Project Structure

```text
DecisionOpt-AI-Document-Agent/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
└── chroma_db/
    └── Local vector database files
```

Note: `chroma_db/` is created by the application when documents are indexed.

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.11 or 3.12
- Ollama
- Git
- Visual Studio Code or another Python IDE

Download Ollama: https://ollama.com/download

Verify the installations:

```bash
python --version
ollama --version
```

### Step 1: Clone the Repository

```bash
git clone https://github.com/Krithikadp759/DecisionOpt-AI-Document-Agent.git
```

### Step 2: Navigate to the Project Directory

```bash
cd DecisionOpt-AI-Document-Agent
```

### Step 3: Create a Virtual Environment

```bash
py -3.11 -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 5: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Download the Ollama Models

Download the chat model:

```bash
ollama pull llama3.2
```

Download the embedding model:

```bash
ollama pull nomic-embed-text
```

Verify the installed models:

```bash
ollama list
```

Make sure Ollama is running before launching the application. If required, start it in a separate terminal:

```bash
ollama serve
```

### Step 7: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal. The default Streamlit address is:

```text
http://localhost:8501
```

---

## How to Use the Application

1. Launch DecisionOpt using Streamlit.
2. Upload one or more PDF or TXT documents.
3. Select **Index uploaded documents**.
4. Wait for the application to extract, split, embed, and index the document content.
5. Enter a question related to the uploaded documents.
6. Select the number of relevant passages to retrieve.
7. Click **Generate answer**.
8. Review the generated response.
9. Expand **View retrieved source passages** to inspect the supporting document content.

---

## Important Implementation Details

- The application uses a chunk size of 1,000 characters and a chunk overlap of 150 characters.
- The number of retrieved passages can be selected between 1 and 8, with a default of 4.
- Document source names and page numbers are retained as metadata.
- A new indexing operation replaces the previously indexed collection.
- The ChromaDB database is stored locally in the project directory.
- The application uses a temperature of 0 for answer generation.
- Scanned or image-only PDFs require OCR before their text can be extracted.
- Response speed depends on available system resources and the selected local models.

---

## Privacy Considerations

DecisionOpt uses locally hosted Ollama models for document embedding and answer generation.

However, local execution does not automatically guarantee complete data security.

- Avoid exposing the application to public networks without appropriate security controls.
- Protect confidential documents and local database files.
- Review storage and logging configurations before processing sensitive information.

---

## Future Enhancements

- Add DOCX and additional document format support.
- Implement OCR for scanned PDFs.
- Support multiple persistent document collections.
- Add conversation history and chat memory.
- Improve source citations and answer traceability.
- Introduce hybrid keyword and semantic search.
- Add automated tests for document processing and retrieval.
- Improve model availability checks and error handling.

---

## Skills Demonstrated

- Python Application Development
- Generative AI and Large Language Models
- Retrieval-Augmented Generation (RAG)
- LangChain Framework
- Prompt Engineering
- Vector Embeddings
- Semantic Search
- ChromaDB Vector Database
- Local LLM Integration using Ollama
- PDF Processing
- Streamlit Application Development

---

## Author

**Krithika D P**

- GitHub: https://github.com/Krithikadp759
- LinkedIn: https://www.linkedin.com/in/krithika-d-p-850123257/

**Project Repository:**  
https://github.com/Krithikadp759/DecisionOpt-AI-Document-Agent


