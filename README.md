# Financial Forecasting Agent for TCS

## Project Overview
This FastAPI app is an AI agent that generates qualitative business outlook forecasts for TCS by analyzing recent financial documents and earnings transcripts. It uses LangChain for agentic chaining: the agent reasons step-by-step, calls tools to extract data, performs RAG analysis, and synthesizes a forecast. Design choices: Modular tools for separation of concerns; RAG for qualitative insights to handle large docs; Pydantic for structured output.

## Agent & Tool Design
- **Agent**: LangChain ZERO_SHOT_REACT agent with OpenAI GPT-4o-mini. Master prompt guides multi-step analysis: fetch docs, extract metrics, analyze themes, synthesize forecast.
- **FinancialDataExtractorTool**: Scrapes TCS site, downloads PDFs, uses pdfplumber + LLM to extract metrics (e.g., revenue, profit).
- **QualitativeAnalysisTool**: RAG stack (PyPDFLoader, Recursive splitter, OpenAI embeddings, FAISS vector DB, RetrievalQA chain) on transcripts for semantic search/themes/sentiment.
- **MarketDataTool** (optional): yfinance for stock price context.

## AI Stack and Reasoning Approach
- **Stack**: LangChain (agent chaining, RAG), OpenAI (LLM/embeddings), FAISS (vector DB).
- **Tools/Models**: pdfplumber (PDF parsing, no OCR needed as text-extractable); OpenAI GPT-4o-mini (function-calling via agents, synthesis); Embeddings for RAG.
- **AI Achievements**: Retrieves docs from TCS site; Extracts metrics (e.g., revenue growth); Synthesizes themes (e.g., AI opportunities) end-to-end; Outputs structured JSON.
- **Guardrails/Evaluation**: Grounding prompts (e.g., "analyze based on text only"); Retries not implemented (tradeoff: simplicity); Evaluation via verbose agent logs.
- **Limits/Tradeoffs**: Hallucinations mitigated by RAG retrieval; PDF table extraction imperfect (mitigated by LLM summarization); No real-time updates (mitigated by scraping latest).

## Setup Instructions
1. Clone repo: `git clone <repo_url>`
2. Install deps: `pip install -r requirements.txt`
3. Set up MySQL:
   - Install MySQL 8.0.
   - Create DB: `CREATE DATABASE forecast_db;`
   - Update .env with credentials.
4. Copy .env.example to .env and add OPENAI_API_KEY.
5. The app will auto-create the logs table.

## How to Run
- Start server: `uvicorn app.main:app --reload`
- Test endpoint: POST to http://localhost:8000/generate_forecast with JSON {"task": "Analyze the financial reports and transcripts for the last three quarters and provide a qualitative forecast for the upcoming quarter."}