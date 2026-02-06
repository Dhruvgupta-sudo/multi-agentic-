# Project Structure & File Analysis

This document describes the role and purpose of every file in the system.

## 📂 Core Configuration (Converted to `core` module)

| File                       | Purpose                                                                                                          |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **`core/config.py`**       | A Python module that loads variables from `.env`. Other scripts import from here to avoid direct `.env` reading. |
| **`core/database.py`**     | Handles the **PostgreSQL** connection. Contains functions to get a DB connection and initialize tables.          |
| **`core/vector_store.py`** | Handles the **ChromaDB** connection. Initializes the vector client and the embedding function (OpenAI).          |
| **`.env`**                 | Stores **secrets** and **environment variables** (Database URL, OpenAI API Key). **Critical** for connection.    |
| **`requirements.txt`**     | Lists all Python libraries required (`langchain`, `openai`, `psycopg2`, `chromadb`, etc.).                       |

## 📂 Data & Scripts (Converted to `scripts` folder)

| File                          | Purpose                                                                                                                                 |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **`scripts/setup_db.py`**     | **Fact Base Loader**. Utility to load invoice data into PostgreSQL. (Note: Data is currently hosted on online Postgres).                |
| **`scripts/ingest_rules.py`** | **Rule Base Loader**. Reads `data/tax_rules.txt`, parses the JSON structure, and embeds it into ChromaDB. Run this to update tax rules. |
| **`data/tax_rules.txt`**      | The **Knowledge Source**. Contains tax laws, deduction limits, and compliance rules in a structured JSON format.                        |

## 📂 Documentation (Moved to `docs` folder)

| File                            | Purpose                                                           |
| ------------------------------- | ----------------------------------------------------------------- |
| **`docs/project_structure.md`** | Reference document describing the file system layout.             |
| **`docs/progress_report.md`**   | Current status of the project, including successful test outputs. |
| **`docs/task.md`**              | Granular checklist of completed and pending tasks.                |

## 📂 Intelligent Agents

| File                                   | Purpose                                                                                                                                          |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| **`agents/intent_router_agent.py`**    | **The Gatekeeper**. Classifies user intent into `INVOICE_QUERY`, `TAX_RULE_QUERY`, or `ITR_GENERATION`.                                          |
| **`agents/itr_orchestrator_agent.py`** | **The Reasoner**. Combines Financial Data + Tax Laws to generate a computed JSON Tax Return.                                                     |
| **`agents/invoice_agent.py`**          | **The Accountant**. Uses an LLM to convert Natural Language questions ("Total sales for X?") into **SQL queries** and executes them on Postgres. |
| **`agents/tax_rules_agent.py`**        | **The Lawyer**. Uses semantic search (RAG) to retrieve relevant snippets from the Tax Rules vector store.                                        |

## 📂 Orchestration & Frontend

| File                   | Purpose                                                                                     |
| ---------------------- | ------------------------------------------------------------------------------------------- |
| **`api.py`**           | **The Backend API**. A FastAPI server that exposes the agents via REST endpoints (`/chat`). |
| **`frontend/`**        | **The React Frontend**. A Vite-based Single Page Application (SPA) for the chat interface.  |
| **`main.py`**          | **The CLI Interface**. (Legacy) Console-based interaction loop.                             |
| **`user_queries.txt`** | **Test Data**. A list of sample natural language queries to test the system's capabilities. |
