# LocalMind 🧠

**Your documents, but make them searchable with AI.**

LocalMind is a local AI-powered PDF assistant. I built it to explore how RAG (Retrieval-Augmented Generation) works beyond simply sending prompts to an LLM.

Ask questions about your documents and get answers grounded in their content, along with the source chunks used.

## What it does

- Extracts text from PDF documents.
- Splits documents into smaller chunks.
- Converts chunks into embeddings and stores them in ChromaDB.
- Retrieves relevant content using semantic search.
- Uses a local LLM to generate answers from retrieved context.
- Shows the source chunks behind each answer.

## Preview

### Home
![LocalMind Home](./documents/screenshots/home.png)

### Document summary
![Document Summary](./documents/screenshots/summary.png)

### Explain key terms
![Key Term Explanations](./documents/screenshots/key-terms.png)

## How it works

```mermaid
flowchart TD
    A[PDF Document] --> B[Text Extraction]
    B --> C[Chunking]
    C --> D[Embeddings]
    D --> E[(ChromaDB)]

    F[User Question] --> G[FastAPI]
    G --> H[Question Embedding]
    H --> E
    E --> I[Relevant Chunks]
    I --> J[Llama 3.2 via Ollama]
    J --> K[Answer + Sources]
    K --> L[React UI]
```

## Tech Stack

- **Frontend:** React, TypeScript, Tailwind CSS
- **Backend:** Python, FastAPI
- **LLM:** Llama 3.2 through Ollama
- **Embeddings:** nomic-embed-text
- **Vector Database:** ChromaDB
- **PDF Processing:** PyPDF

## Run locally

### Prerequisites

Install [Ollama](https://ollama.com/) and pull the required models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### Backend

```bash
cd 01-localmind/backend

python3 -m venv venv
source venv/bin/activate

pip install -r ../requirements.txt
uvicorn main:app --reload
```

### Frontend

Open another terminal:

```bash
cd 01-localmind/frontend

npm install
npm run dev
```

Make sure Ollama is running and ingest your PDF before asking questions:

```bash
cd 01-localmind/backend
python ingest_pdf.py
```

## What's next?

- [ ] Upload PDFs directly through the UI
- [ ] Support multiple documents
- [ ] Add chat history
- [ ] Experiment with reranking
- [ ] Explore advanced RAG techniques

---

Built while learning GenAI, one experiment at a time. 🧵