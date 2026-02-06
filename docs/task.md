# Task List: Multi-Agent Financial Intelligence System

- [x] **Phase 1: Project Setup & Financial Data Layer** <!-- id: 0 -->
  - [x] Create project structure (folders for agents, core, tools) <!-- id: 1 -->
  - [x] Create `requirements.txt` with necessary dependencies (langgraph, langchain, psycopg2, etc.) <!-- id: 2 -->
  - [x] Create `config.py` and `.env.example` (and `.env`) for Database & API keys <!-- id: 3 -->
  - [x] Implement `database.py` for PostgreSQL connection management <!-- id: 4 -->
  - [x] Create `setup_db.py` to ingest `batch1_1.csv` into a structured table (Invoices/Transactions) <!-- id: 5 -->
  - [x] Implement `InvoiceAgent` (Basic tools to query SQL) <!-- id: 6 -->
  - [x] **VERIFICATION**: Test `InvoiceAgent` with simple queries against the loaded data <!-- id: 7 -->

- [ ] **Phase 2: RAG Knowledge Base (Tax Rules)** <!-- id: 8 -->
  - [ ] Set up ChromaDB setup in `vector_store.py` <!-- id: 9 -->
  - [ ] Create dummy/sample tax rules document (since one isn't provided, I'll create a basic one for testing) <!-- id: 10 -->
  - [ ] Create `ingest_rules.py` to embed and store tax rules <!-- id: 11 -->
  - [ ] Implement `TaxRulesAgent` (Tools to query Chroma) <!-- id: 12 -->
  - [ ] **VERIFICATION**: Query `TaxRulesAgent` for specific tax rules <!-- id: 13 -->

- [x] **Phase 3: Orchestration & Intent Routing** <!-- id: 14 -->
  - [x] Implement `IntentRouterAgent` (Classifies query as 'Invoice' or 'Tax' or 'ITR') <!-- id: 15 -->
  - [x] Implement `main.py` (or `orchestrator.py`) to handle the loop <!-- id: 16 -->
  - [x] **VERIFICATION**: Test end-to-end flow with mixed queries <!-- id: 17 -->
  - [x] **VERIFICATION**: specific queries route to correct agents <!-- id: 18 -->

- [x] **Phase 4: ITR Generation & Validation** <!-- id: 19 -->
  - [x] Implement `ITROrchestratorAgent` (Logic to combine data + rules) <!-- id: 20 -->
  - [x] Update `main.py` to handle `ITR_GENERATION` intent <!-- id: 21 -->
  - [x] **VERIFICATION**: Generate a full ITR JSON for a sample client <!-- id: 22 -->
  - [x] **VERIFICATION**: Generate a sample ITR from the test data <!-- id: 23 -->

- [x] **Phase 5: Modern Web Interface (React + FastAPI)** <!-- id: 24 -->
  - [x] **Backend**: Create `api.py` (FastAPI) to expose agents <!-- id: 25 -->
  - [x] **Frontend**: Initialize Vite React project <!-- id: 26 -->
  - [x] **Frontend**: Build Chat UI components <!-- id: 27 -->
  - [x] **Integration**: Connect React to FastAPI <!-- id: 28 -->
- [x] **Improvement: UI Formatting** <!-- id: 29 -->
  - [x] **Fix**: Pretty print or format JSON output for ITR/legal queries in the chat UI <!-- id: 30 -->
