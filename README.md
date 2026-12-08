# AI-Powered Log Analyzer

An intelligent application log analysis tool that detects errors and warnings, retrieves relevant historical incidents, and generates AI-assisted incident investigations.

## Project Overview

The AI Log Analyzer helps application support engineers investigate application failures more efficiently.

It combines Python-based log processing, LangGraph workflow orchestration, LangChain LLM integration, Gemini AI, and ChromaDB-based historical incident retrieval.

## Key Features

- **Log Ingestion:** Upload application log files in TXT and LOG formats.
- **Error Detection:** Identify errors and warnings automatically.
- **AI Investigation:** Use Gemini to investigate application failures.
- **Historical Incident Retrieval:** Retrieve relevant incidents using ChromaDB.
- **RAG Integration:** Provide historical incident context to the AI investigation.
- **Workflow Orchestration:** Manage processing stages using LangGraph.
- **Incident Severity:** Display evidence-based severity assessments, including provisional classifications.
- **Dashboard:** Visualize incident metrics using Streamlit.
- **Report Export:** Download investigation reports as TXT files.
- **Input Validation:** Reject empty, oversized, invalid-encoding, and blank-only files.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| LangChain | LLM integration |
| LangGraph | Workflow orchestration |
| Google Gemini | AI-powered investigation |
| ChromaDB | Vector database |
| Streamlit | Interactive dashboard |
| python-dotenv | Environment variable management |

## Application Architecture

```text
       Application Log File
                |
                v
         Python Log Parser
                |
                v
        Error and Warning
             Detection
                |
                v
        LangGraph Workflow
                |
          +-----+------+
          |            |
          v            v
    ChromaDB         LangChain
    Historical      + Gemini AI
    Retrieval           |
          |             |
          +------+------+
                 |
                 v
        Incident Investigation
                 |
                 v
          Streamlit Dashboard
                 |
                 v
          Downloadable Report
```

## Project Structure

```text
AI-Log-Analyzer/
|
|-- data/
|   |-- sample_logs.txt
|
|-- knowledge_base/
|   |-- historical_incidents.txt
|
|-- src/
|   |-- log_analyzer.py
|   |-- llm_test.py
|   |-- llm_analyzer.py
|   |-- agent_workflow.py
|   |-- knowledge_retriever.py
|   |-- streamlit_app.py
|
|-- .env
|-- .gitignore
|-- README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Harshapagadala/AI_log_analyzer.git
cd AI_log_analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install langchain langgraph langchain-community langchain-google-genai chromadb streamlit fastapi uvicorn python-dotenv pandas
```

### 4. Configure your Google API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never commit your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run src/streamlit_app.py
```

Open the local Streamlit URL displayed in your terminal.

## Testing

The project includes synthetic application logs and historical incident examples.

Test scenarios include:

- Database connection timeout.
- Order processing failure.
- Inventory response delay.
- Empty file uploads.
- Files exceeding the 5 MB upload limit.
- Invalid UTF-8 encoding.
- Files containing only blank lines.

## Security Considerations

- API keys are stored in environment variables.
- `.env` and virtual environment folders are excluded through `.gitignore`.
- Only synthetic sample logs are included in this demonstration.
- Production logs containing confidential information should not be uploaded to external AI services without appropriate authorization and security controls.

## Future Enhancements

- Structured AI investigation output.
- Improved historical incident relevance scoring.
- Advanced severity classification.
- PDF incident report generation.
- FastAPI backend integration.
- Production-ready deployment and authentication.

---

**Project:** AI-Powered Log Analyzer  
**Status:** Working prototype  
**Focus:** Intelligent application monitoring and incident investigation
