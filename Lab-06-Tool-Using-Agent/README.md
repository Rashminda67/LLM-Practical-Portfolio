# Lab 06 – Building a Tool-Using AI Agent with Ollama

**Module:** PUSL 3205 – Large Language Models and Generative AI  
**Project:** Intelligent University Assistant

## Objective

Develop a local tool-using AI agent, extend it with desktop automation, short-term conversation history, persistent SQLite memory, document retrieval using the Lab 05 knowledge base, Google Calendar and n8n workflow automation.

## Technologies

Python 3.12, VS Code, Ollama, Llama 3.2 3B, LangChain, PyAutoGUI, PyGetWindow, psutil, SQLite, Qwen3 Embedding 0.6B, ChromaDB, Google Calendar API, OAuth 2.0, FastAPI, Docker and n8n.

## Architecture

```mermaid
flowchart TD
    A[User request] --> B[LLM with registered tools]
    B --> C[Desktop tools]
    B --> D[SQLite memory]
    B --> E[Lab 05 ChromaDB retrieval]
    B --> F[Calendar tools]
    C --> G[Tool results]
    D --> G
    E --> G
    F --> G
    G --> B
    B --> H[Final response]
```

## Setup

From the Lab 06 directory in PowerShell:

```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

Use `ollama list` to verify models. Start Ollama if necessary. Select the virtual environment in VS Code.

## Part A – Desktop agent

Run `python part_a_agent.py`. Six tools are registered: Calculator, date/time, Notepad, file search, file creation and system information. Calculator automation opens the Windows application; the returned arithmetic result is independently computed by a restricted AST evaluator, not read from the GUI. Confirm file search and writes locally. File creation refuses overwrites.

## Part B – Memory

Run `python part_b_memory_agent.py`. The agent retains up to six recent user/assistant exchanges in process memory and stores explicitly supplied, approved profile facts in `student_memory.db`. The memory search tool retrieves these facts. Test with `My name is Alex`, approve saving, ask `What is my name?`, then restart and repeat the question. This implementation uses a single local demonstration profile, not a multi-user database.

## Part C – University RAG

Run Lab 05 ingestion first. The default database path is `../Lab-05-RAG-Architecture/vector_store`, collection `university_handbook_v1` in the supplied replacement code, with the same `qwen3-embedding:0.6b` model and zero-based `page` metadata used in the preceding individual practical. If your local directory or collection differs, set `LAB05_VECTOR_DIR` and `LAB05_COLLECTION` in PowerShell before launching. Use the same embedding model as ingestion; this code does not create an empty replacement collection. The actual reported Lab 05 collection is `university_documents` with 102 chunks. For this portfolio, the local configuration is therefore:

```powershell
$env:LAB05_VECTOR_DIR = (Resolve-Path ..\Lab-05-RAG-Architecture\vector_store).Path
$env:LAB05_COLLECTION = "university_documents"
```

The source-page conversion assumes zero-based page metadata; the display convention must match the index created by Lab 05.

Run `python part_c_rag_agent.py`. The agent selects Calculator, memory search or university knowledge search. The RAG tool retrieves five chunks with document and PDF page labels. The LLM is instructed to answer from evidence and abstain when evidence is missing.

Reference test: the supplied NSBM Computing Awards Handbook describes a four-year Computer Science degree (PDF page 12), a three-year Multimedia degree (page 18), and a 3-credit core Artificial Intelligence module in Year 4 Computer Science (page 14). These are source-based reference answers, not measured agent outputs.

## Part D – Calendar

Enable Google Calendar API in your own Google Cloud project. Configure OAuth consent (External with your test account, or Internal if eligible); create a Desktop app OAuth client and save the downloaded file locally as `credentials.json`. Run `python part_d_calendar_agent.py` and approve OAuth in the browser. The first successful authorization creates `token.json`. The tools check today's schedule in Asia/Colombo and create non-overlapping events only after a terminal confirmation. An API key alone does not authorize access to a private calendar.

## Part E – n8n

The supplied `n8n/SETUP.md` describes the configuration. Build a simple workflow, then connect Chat Trigger, AI Agent, Ollama Chat Model, Simple Memory, Google Calendar search and approval-gated event creation. The final exercise extends the agent with a local RAG HTTP endpoint, Google Sheets, Google Docs and Gmail. The proposed workflow uses dummy records and a test account, fixed destinations for records, and human review before external writes. No connected workflow or Google account is supplied.

| Service | Purpose and intended control |
|---|---|
| RAG HTTP API | POST a question to the local retrieval endpoint with a private API key; return handbook passages and source metadata. |
| Calendar | Read schedules and check conflicts; create events only after approval. |
| Sheets | Read a selected dummy student record; update approved fields only. |
| Docs | Generate an approved document with title and body. |
| Gmail | Send an approved notification to a test recipient. |

The n8n workflow uses `http://host.docker.internal:11434` to access Ollama from Docker and a Web application OAuth client, distinct from the Python Desktop app OAuth client. The timezone is `Asia/Colombo`. Further exercise planning includes scheduled weather and currency notifications, GitHub activity monitoring, multi-agent routing and research monitoring; these are design extensions, not deployed workflows.

## Testing and evidence

The following table separates reported local evidence from intended tests. No integration is marked successful merely because its source code exists.

| Activity | Evidence / outcome |
|---|---|
| Part A: calculator | Uploaded `agent.py` contains Windows Calculator automation; the reference arithmetic test `25 × 4` equals 100. GUI execution output was not available. |
| Part A: additional tools | Supplied code registers date/time, Notepad, file search, file creation and system-information tools. Individual execution results were not available. |
| Part B: memory recall | A reported agent response retrieved the example name `Alex`. |
| Part B: SQLite | Reported database query returned `[(name, Alex), (degree, Data Science), (preference, Machine Learning)]` (displayed here without Python string quotation marks). |
| Part C: knowledge base | ChromaDB inspection returned `university_documents` with 102 chunks; the RAG configuration was set to the existing Lab 05 collection. |
| Part C: academic answers | Reference facts from the handbook include Computer Science duration (4 years, p. 12) and Multimedia duration (3 years, p. 18); complete agent answer logs were not available. |
| Part D: Google OAuth | Google Calendar authentication was configured during development; a reported 403 access-denied issue illustrates the need for OAuth test-user authorization. Successful Calendar read/write was not independently established. |
| Part E: Docker | Reported Docker installation and `hello-world` execution succeeded. |
| Part E: n8n | Local workflow configuration and Google Calendar tool testing were undertaken; a complete successful execution trace and final workflow export were not available. |
| Final exercise | Architecture and setup for RAG, Calendar, Sheets, Docs and Gmail are documented; full end-to-end execution is not verified. |

The Python scripts and the configured workflow guide are implementation evidence. Local screenshots, `results/test_results.csv`, and a sanitized n8n workflow JSON, where present, are execution evidence. OAuth secrets, tokens, private profile data and real student records must remain excluded from Git.

## Observations and Reflection

The practical design demonstrates the distinction between a conventional chatbot and an agent that can select and invoke external tools. The manual execution loop makes tool arguments and returned results visible, helping to explain the relationship between the LLM and deterministic operations. Separating desktop, memory, retrieval and calendar components makes the implementation easier to understand and maintain.

Short-term conversation history and persistent SQLite records address different aspects of memory. Reusing the previous laboratory's vector database avoids unnecessary re-indexing and demonstrates how retrieval can be exposed as an agent tool. Source metadata makes it possible to inspect the academic evidence. OAuth and explicit approval are important for operations that change external accounts, such as creating events or sending notifications.

The design also has limitations: a small local language model can choose the wrong tool, GUI automation depends on window focus, retrieval may return incomplete evidence, and local models may respond slowly on limited hardware. Tool validation, bounded execution loops, confirmation and evidence inspection help manage these risks. The recorded memory lookup and SQLite records demonstrate the practical distinction between a generated response and a persistent data source. OAuth errors and the Docker setup show that integration reliability depends on authorization and networking as well as model quality. A successful tool invocation is not the same as successful completion of the user’s intent, so external writes require verification and explicit approval.

## Learning Outcomes

- Understand tool calling and agent execution loops.
- Integrate Windows desktop utilities using Python.
- Differentiate short-term conversation memory and persistent SQLite memory.
- Reuse an existing document vector database as a RAG tool.
- Understand OAuth authorization, calendar integration and workflow automation.
- Recognize the importance of human approval and validation for external actions.

## Conclusion

This laboratory provides a practical framework for building a tool-using university AI assistant with a locally hosted language model. The Python implementation combines desktop automation, memory and retrieval with an extensible tool execution loop. The calendar and n8n activities illustrate how the design can be extended to authorized external services and administrative workflows. The architecture demonstrates the value of combining an LLM with deterministic tools and document evidence rather than relying solely on generated answers. The reported memory and database checks demonstrate concrete progress, while the final multi-service workflow remains an implementation and integration design rather than a verified end-to-end deployment. Future improvements could include stronger tool-selection validation, multi-user memory isolation, retrieval evaluation and more robust error handling.

## References

- https://ollama.com/
- https://docs.langchain.com/
- https://docs.trychroma.com/
- https://developers.google.com/workspace/calendar/api/quickstart/python
- https://docs.n8n.io/

---
[Return to portfolio](../README.md) · [Final reflection](../Final-Reflection.md)
