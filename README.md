# Multi-Agent Financial Intelligence System

A sophisticated AI-powered financial assistant that leverages a multi-agent architecture to handle complex financial tasks. The system integrates Natural Language Processing (NLP), Retrieval-Augmented Generation (RAG), and SQL generation to provide accurate responses regarding invoices, tax rules, and Income Tax Return (ITR) generation.

## 🚀 Key Features

- **Intelligent Intent Routing**: Analyze user queries and route them to the specialized agent (Invoice, Tax, or ITR).
- **Invoice Intelligence**: Converts natural language questions into secure SQL queries to retrieve invoice data from a PostgreSQL database.
- **Tax Rules Expert (RAG)**: Retrieves relevant tax sections and rules from a vector database (ChromaDB) to answer compliance questions.
- **ITR Automation**: Orchestrates data from invoices and tax rules to generate a preliminary Income Tax Return (ITR) JSON structure.
- **Modern Web Interface**: A reactive frontend built with React (Vite) and a robust FastAPI backend.

## 🏗️ System Architecture

The system follows a modular multi-agent design:

1.  **Intent Router Agent**: The entry point that classifies the user's intent.
2.  **Invoice Agent**: Handles structured data queries ("Show me invoices from Client X").
3.  **Tax Rules Agent**: Handles unstructured text queries ("What is the deduction limit for 80C?").
4.  **ITR Orchestrator Agent**: Synthesizes information from both sources to computation tax liabilities.

## 🛠️ Technology Stack

- **Backend**: Python, FastAPI
- **Frontend**: React, Vite, TailwindCSS (assumed standard)
- **AI/LLM**: OpenAI GPT-4, LangChain, LangGraph
- **Database**: PostgreSQL (Structured Data), ChromaDB (Vector Data)
- **Tools**: Pandas, Psycopg2, Uvicorn

## � Prerequisites

- Python 3.10+
- Node.js & npm
- PostgreSQL Database (Local or Cloud like Neon)
- OpenAI API Key

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Backend Setup

Create a virtual environment (recommended):

```bash
python -m venv env
# Windows
.\env\Scripts\activate
# Mac/Linux
source env/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

**Environment Variables**:
Create a `.env` file in the root directory based on the following template:

```ini
DATABASE_URL="postgresql://neondb_owner:npg_18sbJykfNTPe@ep-misty-snow-ahgc1are-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
LLM_PROVIDER=openai
LLM_MODEL=gpt-4
LLM_API_KEY=sk-your-openai-api-key
LLM_TEMPERATURE=0
```

### 3. Database Initialization

Run the initialization scripts to populate your databases.

**Structured Data (Invoices)**:

```bash
python scripts/setup_db.py
```

**Vector Data (Tax Rules)**:

```bash
python scripts/ingest_rules.py
```

### 4. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

## 🚀 Usage

### Option 1: Command Line Interface (CLI)

Run the interactive CLI mode to chat with the agents directly in your terminal:

```bash
python main.py
```

### Option 2: Web Application

1.  **Start the Backend API**:

    ```bash
    python api.py
    ```

    The API will run at `http://localhost:8000`. API Docs are available at `http://localhost:8000/docs`.

2.  **Start the Frontend**:
    Open a new terminal, navigate to `frontend`, and run:
    ```bash
    npm run dev
    ```
    Open the URL shown (usually `http://localhost:5173`) in your browser to interact with the Chat UI.

## 📂 Project Structure

```
.
├── agents/                 # Agent logic (Router, Invoice, Tax, ITR)
├── chroma_db/              # Local vector store data
├── core/                   # Core configurations (DB, Config)
├── data/                   # Raw data files (PDFs, CSVs)
├── docs/                   # Documentation and task tracking
├── frontend/               # React application
├── scripts/                # Utility scripts (Semtup, Ingest)
├── api.py                  # FastAPI entry point
├── main.py                 # CLI entry point
└── requirements.txt        # Python dependencies
```

## 🤝 Contributing

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request
