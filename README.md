# Large Language Models and Generative AI – Practical Portfolio

**Module:** PUSL 3205 – Large Language Models and Generative AI  
**University:** NSBM Green University | University of Plymouth  
**GitHub Repository:** [LLM-Practical-Portfolio](https://github.com/Rashminda67/LLM-Practical-Portfolio)

## Overview

This repository presents my practical learning journey throughout the Large Language Models and Generative AI module. It brings together six laboratory activities covering the progression from traditional machine learning and natural language processing to transformer-based language models, fine-tuning, retrieval-augmented generation (RAG), and intelligent tool-using AI agents.

The portfolio demonstrates how theoretical concepts can be applied to practical problems through programming, experimentation, system development, and critical reflection. Each laboratory directory contains its own documentation, implementation files and available supporting evidence, allowing the work to be reviewed independently.

## Portfolio Objectives

- Develop an understanding of machine learning and natural language processing fundamentals.
- Explore practical applications of large language models in everyday life.
- Understand transformer architecture, attention mechanisms and language model training.
- Investigate parameter-efficient fine-tuning for domain-specific tasks.
- Develop a document-grounded question-answering application using RAG.
- Explore AI agents, tool calling, persistent memory and workflow automation.
- Reflect critically on model performance, limitations, responsible AI and future improvements.

## Laboratory Activities

| Lab | Laboratory | Key Topics | Documentation |
| --- | --- | --- | --- |
| 01 | Machine Learning | Sentiment analysis, text preprocessing, Bag of Words, Logistic Regression and SVM | [Lab 01 README](Lab-01-Machine-Learning/README.md) |
| 02 | LLM in Everyday Life | Real-world applications, group discussion, AI solution design and responsible use | [Lab 02 README](Lab-02-LLM-Everyday-Life/README.md) |
| 03 | Tiny Transformer | Tokenization, self-attention, transformer architecture, training and text generation | [Lab 03 README](Lab-03-Tiny-Transformer/README.md) |
| 04 | LLM Fine-Tuning | Domain-specific datasets, pretrained models, LoRA and model evaluation | [Lab 04 README](Lab-04-LLM-Fine-Tuning/README.md) |
| 05 | RAG Architecture | PDF processing, embeddings, ChromaDB, semantic retrieval and a University AI Assistant | [Lab 05 README](Lab-05-RAG-Architecture/README.md) |
| 06 | Tool-Using AI Agents | Tool calling, desktop automation, SQLite memory, RAG integration, Google Calendar and n8n | [Lab 06 README](Lab-06-Tool-Using-Agent/README.md) |

## Repository Structure

```text
LLM-Practical-Portfolio/
├── README.md
├── Lab-01-Machine-Learning/
│   └── README.md
├── Lab-02-LLM-Everyday-Life/
│   └── README.md
├── Lab-03-Tiny-Transformer/
│   └── README.md
├── Lab-04-LLM-Fine-Tuning/
│   └── README.md
├── Lab-05-RAG-Architecture/
│   └── README.md
├── Lab-06-Tool-Using-Agent/
│   └── README.md
├── .gitignore
└── Final-Reflection.md
```

The tree shows the main navigation structure. Individual laboratory folders also contain relevant notebooks, Python scripts, screenshots, results, group activity materials or setup instructions, as appropriate to the task.

## Technologies and Tools

| Category | Technologies |
| --- | --- |
| Programming and development | Python, Visual Studio Code, Jupyter Notebook, Google Colab |
| Machine learning and analysis | pandas, NumPy, scikit-learn, Matplotlib, PyTorch |
| Language models and fine-tuning | Hugging Face Transformers, PEFT, LoRA, Ollama |
| Retrieval-augmented generation | LangChain, ChromaDB, Qwen3 Embeddings, Llama 3.2, PyMuPDF |
| Application development | Streamlit, FastAPI |
| AI agents and automation | LangChain tool calling, SQLite, PyAutoGUI, Docker, n8n, Google APIs |
| Version control | Git and GitHub |

## Practical Learning Progression

```mermaid
flowchart TD
    A[Lab 01: Machine Learning] --> B[Lab 02: LLM Applications]
    B --> C[Lab 03: Tiny Transformer]
    C --> D[Lab 04: Fine-Tuning]
    D --> E[Lab 05: RAG Architecture]
    E --> F[Lab 06: Tool-Using AI Agents]
    F --> G[Final Reflection]
```

The first two laboratories establish a foundation in text processing, classification and real-world LLM applications. Labs 03 and 04 explore how language models are constructed, trained and adapted. Lab 05 introduces external knowledge retrieval using the NSBM Computing Awards Handbook, while Lab 06 extends the system with tool execution, memory and workflow automation.

## Running the Laboratory Projects

Clone the repository and open it in Visual Studio Code:

```bash
git clone https://github.com/Rashminda67/LLM-Practical-Portfolio.git
cd LLM-Practical-Portfolio
```

Navigate to the relevant laboratory directory and follow its README for environment setup, dependencies and execution instructions. GPU-based training can be performed using Google Colab where required. Local RAG and agent applications require the appropriate Ollama models and locally generated data stores. Google service integrations require separately authorized credentials.

## Documentation and Supporting Evidence

Each laboratory README serves as the entry point for reviewing its objectives, implementation, observations, learning outcomes and limitations. Refer to the relevant notebooks, source code, available results and screenshots for practical evidence. Local environments, private credentials and generated databases should not be published in the repository.

## Final Reflection

The final reflection discusses my learning experience across the six laboratories, technical development, challenges, problem-solving strategies, responsible AI considerations and opportunities for further improvement.

**[Read the Final Reflection](Final-Reflection.md)**

## Conclusion

This portfolio brings together the core concepts and practical techniques introduced throughout the module. It reflects my progression from foundational machine learning methods to the development of document-grounded and tool-using AI applications. The experience has strengthened my understanding of language models and the importance of reliable retrieval, careful evaluation, secure integration and responsible AI system design.

---

*Academic practical portfolio prepared for PUSL 3205 – Large Language Models and Generative AI.*  
  
  
[Return to portfolio](../README.md) · [Final reflection](../Final-Reflection.md)
