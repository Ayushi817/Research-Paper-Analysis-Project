# Research Paper Analyzer

An AI-powered web application that lets you upload a research paper (PDF), automatically extracts and organizes its sections, generates structured summaries per section, and provides a RAG-based chatbot to answer questions about the paper.

## Features

- **PDF Upload** — Upload any research paper in PDF format
- **Section Extraction** — Automatically detects and extracts sections (abstract, numbered headings, subsections)
- **LLM Section Refinement** — Uses an LLM to clean noisy section metadata (removes figure captions, fragments, etc.)
- **Per-Section Summaries** — Generates detailed, structured summaries for any section on demand
- **RAG Chatbot** — Ask questions about the paper; answers are grounded strictly in the paper's content via FAISS + RetrievalQA

## Tech Stack

| Layer         | Technology                            |
| ------------- | ------------------------------------- |
| Web Framework | Flask                                 |
| LLM           | Groq API (`ChatGroq`)                 |
| Embeddings    | HuggingFace (`HuggingFaceEmbeddings`) |
| Vector Store  | FAISS (via `langchain-community`)     |
| PDF Parsing   | `pdfplumber`                          |
| RAG Chain     | `langchain-classic` (`RetrievalQA`)   |
| Environment   | `python-dotenv`                       |

## Project Structure

```
Research-Paper-Analysis-Project-main/
├── app.py                          # Flask app — routes and orchestration
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variable template
├── src/
│   ├── load_and_extract_text.py    # PDF text extraction & regex section detection
│   ├── detect_and_split_section.py # LLM-based section refinement & content splitting
│   ├── get_summary.py              # Per-section LLM summary generation
│   ├── create_vector_db.py         # FAISS vector DB creation
│   └── RAG_retrievel_chain.py      # RAG RetrievalQA chain
├── templates/
│   └── index.html                  # Single-page frontend
├── static/
│   ├── hero2.jpg
│   └── hero3.jpg
└── uploads/                        # Uploaded PDFs (auto-created)
```

## Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd Research-Paper-Analysis-Project-main
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> Use `faiss-gpu` instead of `faiss-cpu` in `requirements.txt` if you have a CUDA-capable GPU.

### 4. Configure environment variables

```bash
cp .env.example .env
```

Then open `.env` and fill in your values:

```env
GROQ_API_KEY=your_groq_api_key_here
LLM_MODEL=llama3-8b-8192
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

- Get a free Groq API key at [console.groq.com](https://console.groq.com)
- `LLM_MODEL` — any model available on Groq (e.g. `llama3-8b-8192`, `mixtral-8x7b-32768`)
- `EMBEDDING_MODEL` — any HuggingFace sentence-transformer model name

### 5. Run the app

```bash
python app.py
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

## Usage

1. **Upload** — Click "Upload Research Paper" and select a PDF file
2. **Wait** — The pipeline extracts text, detects sections, and refines them via LLM (takes ~10–30 seconds)
3. **Select a topic** — Choose any section from the dropdown
4. **Get summary** — Click "Generate Summary" to get a structured breakdown of that section
5. **Chat** — Type a question in the chat box; the RAG system answers using only the paper's content

## API Endpoints

| Method | Endpoint   | Description                                      |
| ------ | ---------- | ------------------------------------------------ |
| `GET`  | `/`        | Serves the frontend                              |
| `POST` | `/upload`  | Upload PDF; returns list of section names        |
| `POST` | `/summary` | `{"topic": "Introduction"}` → structured summary |
| `POST` | `/chat`    | `{"message": "What is attention?"}` → RAG answer |

## Environment Variables

| Variable          | Required | Description                             |
| ----------------- | -------- | --------------------------------------- |
| `GROQ_API_KEY`    | Yes      | API key for Groq LLM service            |
| `LLM_MODEL`       | Yes      | Groq model name (e.g. `llama3-8b-8192`) |
| `EMBEDDING_MODEL` | Yes      | HuggingFace embedding model name        |

## Known Limitations (current proof-of-concept state)

- Single-user only — global state means concurrent users will overwrite each other's sessions
- No input validation on file type (any file can be uploaded, not just PDFs)
- Vector DB is saved to a hardcoded local path; concurrent uploads will conflict
- No tests
- The "Visualizations" section in the UI is a placeholder with no real chart data
