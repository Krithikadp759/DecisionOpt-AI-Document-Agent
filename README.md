# DecisionOpt — AI Document Decision Agent

A local Retrieval-Augmented Generation (RAG) app. Upload PDF/TXT files, index their text in ChromaDB, and ask questions answered by a local Ollama language model.

## Stack
- Python + Streamlit
- LangChain text splitters and prompt pipeline
- Ollama chat model: `llama3.2` (default; change in sidebar)
- Ollama embeddings: `nomic-embed-text` (default)
- ChromaDB vector store
- pypdf for PDF extraction

## 1. Requirements
Use Python 3.11 or 3.12. Install Ollama from https://ollama.com/download.

## 2. Create an environment (Windows PowerShell)
```powershell
cd DecisionOpt_AI_Document_Agent
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt:
```bat
.venv\Scripts\activate.bat
```

## 3. Download local models
Open a terminal where Ollama is available:
```bash
ollama pull llama3.2
ollama pull nomic-embed-text
ollama list
```
Keep Ollama running. On most desktop installations it runs as a background service. If needed, run `ollama serve` in a separate terminal.

## 4. Run the app
```bash
streamlit run app.py
```
Open the local URL printed in the terminal (usually http://localhost:8501).

## 5. Use it
1. Upload one or more PDF/TXT documents.
2. Click **Index uploaded documents**.
3. Enter a question and click **Generate answer**.
4. Expand retrieved passages to inspect the source text and page numbers.

## Notes
- This starter version replaces the previous indexed collection when you index a new batch.
- Text-based PDFs work directly. Scanned/image-only PDFs need OCR before indexing.
- The app is designed for local use. Avoid uploading confidential documents to a public deployment without adding authentication and appropriate data protections.
- Model speed depends on your computer's RAM/CPU/GPU.
