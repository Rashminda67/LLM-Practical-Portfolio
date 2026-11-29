# Lab 05 – Retrieval-Augmented Generation (RAG) Architecture

**Module:** PUSL 3205 – Large Language Models and Generative AI  
**Project:** University AI Knowledge Assistant  
**Scope:** Individual practical (Lab Sheet 5, pages 1–4)

## Objective

Develop a local document-grounded question-answering application using Ollama, LangChain, ChromaDB and Streamlit. Support multiple PDF documents, user uploads, persistent indexing and page-level source references.

## Knowledge base

The primary document is `COMPUTING AWARD HANDBOOK_MOHE (2).pdf`, the 20-page NSBM Faculty of Computing UGC Computing Awards Handbook. It describes Management Information Systems, Software Engineering, Computer Science, Computer Networks and Multimedia programmes, including module codes, credits, programme duration and career prospects. Course contents may change; the assistant answers from the supplied handbook, not current live university records.

The PDF is not bundled or tracked by Git. Place your authorized local copy in `documents/`.

## Tools and configuration

| Component | Setting |
|---|---|
| IDE | VS Code |
| Python | 3.12 |
| LLM | llama3.2:3b |
| Embedding | qwen3-embedding:0.6b |
| Vector store | ChromaDB (`vector_store/`) |
| Collection (reported local database) | `university_documents` |
| Collection (alternate supplied implementation default) | `university_handbook_v1` |
| Chunk size | 1200 characters in supplied replacement; local indexed configuration may differ |
| Overlap | 200 characters in supplied replacement |
| Retrieval | Top 5 similarity search |
| Temperature | 0 |
| Interface | Streamlit |

The original uploaded pipeline used CrossEncoder reranking of the top 10 candidates to select three chunks. The replacement individual implementation uses top-five similarity search by default, with reranking optional. The actual database reported from the local project uses `university_documents`; this collection is reused in Lab 06. The alternate supplied implementation defaults to `university_handbook_v1`, so the collection name must match the existing index rather than silently creating a new one.

## Architecture

```mermaid
flowchart TD
    A[PDF Documents] --> B[PyMuPDF Extraction]
    B --> C[Text Splitting]
    C --> D[Qwen3 Embeddings]
    D --> E[ChromaDB]
    F[User Question] --> G[Similarity Search]
    E --> G
    G --> H[Retrieved Context]
    F --> I[Prompt]
    H --> I
    I --> J[Llama 3.2]
    J --> K[Answer with Sources]
```

## Setup (Windows PowerShell)

Install Python 3.12 and Ollama, then run from this directory:

```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
```

If Ollama is not running, start it in a separate terminal with `ollama serve`.

## Implementation and execution

1. Place the handbook in `documents/`.
2. Run `python ingest.py` to extract page text, split it, embed it, and persist the vectors. Chunk IDs prevent repeated ingestion of identical files.
3. Run `python rag_pipeline.py` to test the terminal assistant. Type `exit` to stop.
4. Run `python -m streamlit run app.py` to open the chat interface at http://localhost:8501.
5. Upload additional authorized PDFs and click **Process Documents**. Ask questions and inspect retrieved sources.

The source metadata stores zero-based page numbers; the question-answering pipeline converts them to one-based PDF page numbers for display.

## Testing and results

The local ChromaDB inspection reported `university_documents` with **102 indexed chunks** and a persistent `chroma.sqlite3` file. The Streamlit application was reported running at `http://localhost:8501`. These are operational evidence for the index and interface, not proof of answer accuracy. The following reference answers are derived from the actual handbook, not invented model outputs.

| Test question | Reference answer | PDF page |
|---|---|---:|
| How long is the Software Engineering degree? | Four years | 9 |
| What is the code and credit value of Software Verification and Validation? | SE309.3; 3 credits; core in Year 3 of Software Engineering | 10 |
| Is Artificial Intelligence a core module in Year 4 of Computer Science? | Yes, CS403.3, 3 credits | 14 |
| How long is the Multimedia degree? | Three years | 18 |
| How long is the Multimedia internship? | 90 days | 18 |
| What is the tuition fee for Computer Science? | Not specified in the supplied handbook | — |


## Evidence

- `screenshots/01_environment_setup.png`
- `screenshots/02_ollama_models.png`
- `screenshots/03_document_ingestion.png`
- `screenshots/04_vector_store.png`
- `screenshots/05_terminal_chat.png`
- `screenshots/06_streamlit_interface.png`
- `screenshots/07_multiple_pdf_upload.png`
- `screenshots/08_source_references.png`
- `screenshots/09_unknown_question.png`

The filenames above describe the evidence organization used in the project guide; their existence was not verified in the available repository snapshot. The supplied `ingest.py`, `rag_pipeline.py` and `app.py` establish the implementation. The uploaded handbook provides the reference facts. Multiple-PDF ingestion is supported in the code; a successful second-PDF upload and question-by-question model accuracy are not independently established by the available logs.

## Observations and reflection

The reported collection of 102 chunks illustrates how a long handbook can be represented as searchable text segments rather than passed in full to a small language model. Semantic retrieval can identify relevant passages even when a question uses different wording from the handbook. Page-level metadata helps assess whether the retrieved evidence supports the generated answer. Retrieval is not itself a guarantee of correctness: similar degree programmes share module names, and table extraction can separate module codes, credits and headings.

During development, imports involving `DOCUMENTS_DIR` and the inconsistent names `get_vectorstore` and `get_vector_store` caused errors. These issues reinforced the importance of consistent configuration, function interfaces and using the correct Python environment. Once a persistent vector database is available, the same embeddings can be reused by the next laboratory without re-indexing. The distinction between document retrieval and fine-tuning is particularly important: RAG supplies current source material at inference time without changing the LLM weights. The individual task focuses on practical document ingestion and grounded generation rather than advanced group experiments.

## Learning outcomes

- Configure a local LLM environment using Ollama.
- Extract text and page metadata from PDFs.
- Generate embeddings and persist vectors using ChromaDB.
- Implement semantic retrieval and document-grounded generation.
- Build a Streamlit chat interface with multiple PDF uploads.
- Evaluate answer correctness and source relevance.

## Limitations

Scanned PDFs may require OCR. Table layout and chunk boundaries can affect retrieval. Retrieved sources are candidates, not proof of answer correctness. The LLM can still hallucinate; unsupported questions should be tested. The handbook may not reflect current programme rules. Uploaded documents are shared in the local application knowledge base; this is not a multi-user private deployment.

## Conclusion

Lab 05 connects PDF processing, embeddings, persistent vector storage and a local language model within a university question-answering application. The reported database inspection and Streamlit launch demonstrate progress from implementation to local operation. The handbook provides a meaningful reference source for academic questions, and the upload interface supports extending the knowledge base. The system remains limited by retrieval relevance, PDF text extraction and model reliability; no unsupported aggregate accuracy or multi-document test result is asserted. The resulting architecture forms the knowledge-retrieval foundation for Lab 06.

## References

- NSBM Faculty of Computing, UGC Computing Awards Handbook (supplied PDF).
- Lab Sheet 5, PUSL 3205, pages 1–4.
- https://ollama.com/
- https://docs.langchain.com/
- https://docs.trychroma.com/
- https://docs.streamlit.io/

---
[Return to portfolio](../README.md) · [Final reflection](../Final-Reflection.md)
