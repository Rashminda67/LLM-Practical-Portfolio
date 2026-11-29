# Final Reflection – Large Language Models and Generative AI

**Module:** PUSL 3205  
**Assessment:** Individual Practical Portfolio

## 1. Introduction

The six practical laboratories provided a structured exploration of natural language processing, large language models and generative AI. Rather than treating an LLM as a standalone conversational system, the module examined the processes that make intelligent applications possible: transforming text into numerical representations, learning from data, adapting model behavior, retrieving external knowledge and connecting language models to tools. The portfolio illustrates this progression through increasingly complex practical applications developed with Python, VS Code, Google Colab and locally hosted language models.

My main learning from the module is that a useful AI application depends on much more than the choice of language model. Data quality, evaluation methodology, infrastructure, retrieval accuracy, tool validation and the design of human oversight all influence the final result. The laboratories helped me connect theoretical concepts with implementation decisions and recognize the importance of evidence when evaluating AI systems.

## 2. Reflection on the laboratory activities

### Lab 01 – Traditional machine learning and sentiment analysis

The first laboratory established the foundations of text processing through binary sentiment classification. Working with the Amazon, IMDb and Yelp datasets helped me understand that unstructured text must be cleaned and represented numerically before traditional machine learning models can process it. Bag of Words provides a simple representation based on token frequency, and Logistic Regression and Linear SVM provide useful classification baselines.

The distinction between training and test data was particularly important. Fitting the feature vocabulary only on training data prevents information leakage, while accuracy, precision, recall and F1-score describe different aspects of classifier performance. A confusion matrix helps explain errors that a single accuracy value can hide. I also recognized that word counts discard much of the meaning carried by word order, negation and context. The errors associated with text-cleaning functions and DataFrame column names highlighted the importance of checking intermediate outputs before progressing to model training. This laboratory provided the conceptual bridge between traditional NLP and the richer contextual representations used by Transformers.

### Lab 02 – Applying LLMs to an everyday challenge

The second laboratory explored an LLM as a product-development partner through Group 5's Busy Student challenge. UniSync AI was designed as a conceptual student productivity application that combines prioritization, scheduling, deadline reminders and adaptive study planning. The design process demonstrated how natural-language prompts can support problem analysis, brainstorming, feature refinement and the creation of a visual mock-up.

A key insight was that an LLM can expand the range of ideas considered, but its suggestions still require human evaluation. A plausible study plan can conflict with actual calendar commitments or underestimate the time needed for an assignment. A reliable scheduling product would therefore combine AI recommendations with deterministic conflict checks, user preferences and explicit approval. This practical helped me appreciate the importance of translating user needs into specific requirements rather than assuming that a technically impressive AI feature automatically solves a real problem. The outcome documented in the portfolio is a concept and prototype, not a validated productivity application.

### Lab 03 – Building a Tiny Transformer

The third laboratory connected the theory of Transformer architectures with a practical next-token prediction workflow. Preparing TinyStories data, constructing a character vocabulary and creating shifted input-target sequences made the relationship between a training example and the causal language-model objective clearer. Token embeddings represent characters, positional embeddings identify their position in the sequence, and masked self-attention prevents the model from using future tokens during prediction.

I gained a better understanding of why residual connections, normalization, attention heads and feed-forward layers are important to Transformer design. Cross-entropy loss measures prediction error, while validation loss and perplexity provide a basis for evaluating generalization. Autoregressive generation illustrates how predictions become the input for subsequent tokens. The experimental design also clarified that increasing model depth or training duration does not automatically improve validation performance, because additional capacity and computation can lead to diminishing returns or overfitting.

The checkpoint-saving error reinforced the importance of a consistent notebook execution order and preserving the model configuration and vocabulary with the weights. Because the available numerical results were not sufficient to rank the experiment variants, I distinguish architectural understanding and the experiment design from claims about measured performance.

### Lab 04 – Parameter-efficient fine-tuning

The fourth laboratory focused on adapting a small instruction-tuned LLM for a specific customer-support domain. The fictional TechZone question-answer dataset illustrated how domain knowledge and preferred response behavior can be represented through supervised examples. LoRA showed how a model can be adapted without updating every pretrained parameter, while QLoRA introduced the additional memory-saving potential of quantizing frozen model weights.

This laboratory was especially useful for understanding practical resource constraints. My local computer did not have a suitable GPU environment for the fine-tuning workflow, which motivated the use of Google Colab. Package compatibility, accelerator detection and quantization-related errors highlighted the importance of preparing a reproducible runtime before attempting training. A correct reported response about TechZone's Sunday closure provides a qualitative example of domain consistency, but it does not establish overall improvement without a matched baseline evaluation. I learned to separate fluent generation from factual accuracy and to recognize the importance of held-out questions when assessing adaptation.

### Lab 05 – Retrieval-Augmented Generation

The fifth laboratory introduced an alternative to changing model weights: retrieving relevant information from external documents at inference time. The University AI Assistant uses the NSBM Computing Awards Handbook, PDF text extraction, text splitting, Qwen3 embeddings, ChromaDB and Llama 3.2. The Streamlit interface provides a practical way to ask questions and upload additional documents. The reported local vector-store inspection identified 102 indexed chunks, illustrating the transformation of a handbook into a searchable knowledge base.

The most important lesson was that retrieval and generation are distinct stages. Relevant retrieval can reduce unsupported responses, but does not eliminate hallucinations. Similar degree programmes share terminology, and complex module tables can lose their structure during PDF extraction. Chunk size, metadata and the relevance of retrieved passages are important considerations. Page references make responses more transparent, although those references still need to support the claims actually made. Resolving configuration and import errors also reinforced the value of consistent function names and collection settings. This laboratory established a reusable knowledge-retrieval component for the agent in Lab 06. The scope of my Lab 05 documentation is the individual practical, not the separate advanced group activity.

### Lab 06 – Tool-using agents and workflow automation

The final laboratory extended the language model beyond text generation by introducing tool selection, deterministic execution and memory. The desktop agent connects the model to Calculator, date/time, Notepad, file operations and system information. SQLite allows explicitly supplied information to persist beyond a single conversation, while short-term memory maintains recent conversational context. The reported example memory lookup for Alex and the stored name, degree and preference records demonstrate the practical distinction between generating a response and retrieving information from a database.

Reusing the Lab 05 ChromaDB collection as a RAG tool showed how separately developed components can work together. Google Calendar, OAuth, Docker and n8n introduced the additional challenges of integrating external services. The Docker check and configuration work were valuable for understanding the difference between a local Python process and a containerized workflow. The OAuth difficulties demonstrated that correct code alone is insufficient when authorization or service configuration is incomplete. The final multi-service assistant design combines RAG, Calendar, Google Sheets, Google Docs and Gmail, with explicit approval for external changes. The complete end-to-end workflow is not independently verified in the available evidence, so I do not present it as a fully deployed system.

## 3. Technical development and problem-solving

Across the laboratories, I developed a more systematic approach to debugging. Rather than repeatedly installing libraries or changing code without understanding the cause, it is important to identify the failing layer: data loading, package compatibility, interpreter selection, model initialization, vector-store configuration, network connectivity or service authorization. Using separate Python environments helps isolate dependencies, while clear folder structures and requirements files improve reproducibility.

The hardware limitations were a practical lesson in choosing the right tools for a task. Traditional machine learning and local small-model RAG can operate on relatively modest resources, whereas fine-tuning often benefits substantially from a GPU. Selecting compact models, smaller datasets and parameter-efficient methods is therefore an engineering decision involving both feasibility and performance. GitHub also provides a way to organize implementations, documentation and evidence progressively, while excluding large generated assets and sensitive configuration files.

## 4. Critical comparison of approaches

| Technique | Strength | Limitation | Appropriate use |
|---|---|---|---|
| Traditional ML | Efficient and relatively interpretable | Weak contextual understanding with BoW | Defined classification tasks |
| Prompting | Fast and flexible; no training required | Sensitive to instructions and model behavior | Ideation and task guidance |
| Training a Transformer | Demonstrates fundamental language modeling | Requires data, computation and evaluation | Understanding model internals |
| LoRA / QLoRA | Reduces adaptation cost | Requires suitable examples and validation | Consistent domain or task behavior |
| RAG | Uses external source knowledge without retraining | Retrieval and generation errors remain possible | Document-grounded information access |
| Tool-using agents | Connects language to deterministic operations | Requires validation, permissions and error handling | Controlled multi-step assistance |

The approaches are complementary rather than interchangeable. A classifier is often preferable for a narrow prediction task. Fine-tuning is useful for adapting model behavior, while RAG is useful when the answer must come from an external source. Agents combine these capabilities with actions, but they introduce additional reliability and safety requirements. The best architecture is determined by the task, the availability of evidence, computational resources and the consequences of an incorrect response.

## 5. Responsible AI and limitations

The module reinforced the need for human oversight and transparency. AI-generated suggestions should be assessed for accuracy, usefulness and possible unintended effects. In the university assistant, handbook references should be presented with their source and page, and the system should acknowledge when a document does not contain the answer. In the tool-using agent, external writes such as event creation, record updates and email notifications require explicit approval. Private user information, OAuth credentials and API keys must be protected and excluded from public version control.

Reliable evaluation also requires honest documentation. An implementation, a reference answer and an observed model response are different forms of evidence. Missing experimental logs cannot be replaced by assumed performance figures, and a working individual component does not establish that the entire integrated workflow is successful. This distinction is essential to reproducibility and academic integrity.

## 6. Future development

The practical work provides a foundation for more advanced Data Science and AI projects. A useful next direction would be to improve the University AI Assistant through better document parsing, structured metadata, retrieval evaluation and robust abstention when information is unavailable. A controlled evaluation set could measure factual correctness, source relevance, response latency and the reliability of tool selection. Additional improvements could include conversation-aware retrieval, multi-user isolation, better handling of scanned documents and structured verification before external actions.

I would also aim to improve experiment tracking, automated tests, dependency management and security review so that future AI applications are easier to reproduce and maintain. These improvements would help turn educational prototypes into more reliable systems while retaining the transparency necessary for responsible deployment.

## 7. Conclusion

Overall, the PUSL 3205 laboratory series developed my understanding of the complete lifecycle of an AI application, from preprocessing and model evaluation to domain adaptation, knowledge retrieval and tool-based automation. The progression from a simple sentiment classifier to a university assistant clarified how different AI techniques address different problems. It also highlighted the importance of practical engineering, reproducibility, resource awareness and evidence-based evaluation.

The most significant learning outcome is that intelligent applications should combine the strengths of language models with reliable data sources, appropriate algorithms, deterministic tools and meaningful human oversight. I can apply this understanding to future academic research and practical AI projects, with particular attention to designing systems that are useful, explainable, maintainable and responsibly evaluated.

---
[Return to portfolio](README.md)
