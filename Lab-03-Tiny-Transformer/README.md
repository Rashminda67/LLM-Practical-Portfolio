# Lab 03 – Developing a Tiny Transformer Language Model

**Module:** PUSL 3205 – Large Language Models and Generative AI  
**Implementation:** Character-level causal Transformer with training, evaluation, generation and model-setting experiments.

## Objective

Develop a small character-level causal Transformer from scratch to learn next-token prediction, evaluate its performance, generate stories, and examine how model settings affect results.

## Tools and dataset

Python 3.11/3.12, PyTorch, Hugging Face Datasets, Jupyter, Pandas, Matplotlib and optional Gradio. Dataset: [roneneldan/TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories). The notebook streams 500 training and 100 validation stories from the official splits by default. Exact training/validation duplicate stories are excluded from validation. The vocabulary is fitted only on training stories.

## Setup (Windows CMD)

From this lab folder:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
code .
```

If Python 3.12 is not installed, use Python 3.11 or the existing compatible environment. In VS Code install the Microsoft Python and Jupyter extensions. Open `notebooks/lab03_tiny_transformer.ipynb`, select the `.venv` kernel, and run the cells in order. Internet is required for the first dataset access. CUDA is used if PyTorch detects a compatible GPU; CPU also works. For GPU installation, follow the official PyTorch installation selector if needed.

## Tasks and implementation

| Lab task | Implementation |
|---|---|
| 1. Load dataset | Stream independent subsets, display sample stories and plot lengths |
| 2. Preprocess text | Character vocabulary with UNK/EOS; preserve punctuation and case |
| 3. Prepare training data | Contiguous input windows and next-character shifted targets |
| 4. Build architecture | Token/position embeddings, masked multi-head attention, feed-forward layers, residuals and normalization |
| 5. Initialize model | Random initialization, cross-entropy and AdamW |
| 6. Train model | Forward pass, backpropagation, gradient clipping and optimizer updates |
| 7. Monitor training | Training and validation loss per fixed-step epoch, CSV and chart |
| 8. Evaluate | Sampled validation cross-entropy and character-level perplexity |
| 9. Generate stories | Autoregressive top-k and temperature sampling |
| 10. Experiment | Compare layers, attention heads and training epochs with controlled settings |
| 11. Save model | Save weights, configuration and vocabulary; reload and verify generation |
| Optional | Local Gradio story continuation interface |

### Architecture

```mermaid
flowchart TD
    A[Character token IDs] --> B[Token and position embeddings]
    B --> C[Pre-normalization and causal multi-head attention]
    C --> D[Residual addition]
    D --> E[Pre-normalization and GELU feed-forward network]
    E --> F[Residual addition]
    F --> G[Repeat Transformer blocks]
    G --> H[Final normalization and vocabulary projection]
    H --> I[Next-token logits]
```

Baseline: 64-token context, 64-dimensional embeddings, 4 attention heads, 2 Transformer blocks, dropout 0.1, batch size 16, learning rate 0.0003, 3 epochs of 100 sampled batches. These are chosen educational defaults rather than lab-specified values. A fixed-step epoch is not a full pass over the corpus.

## Results and supporting evidence

The notebook implements the following controlled experiment configurations. The available notebook copy does not contain recorded numerical training outputs; therefore no loss or perplexity values are attributed to a run.

| Experiment | Layers | Heads | Epochs | Comparison purpose |
|---|---:|---:|---:|---|
| Baseline | 2 | 4 | 3 | Reference configuration |
| 1 layer | 1 | 4 | 3 | Effect of depth |
| 2 heads | 2 | 2 | 3 | Effect of attention-head count |
| Fewer epochs | 2 | 4 | 2 | Effect of training duration |

Perplexity is exp(mean cross-entropy) on fixed sampled validation windows. It is character-level and should only be compared with runs using the same vocabulary and validation setup.

The notebook is designed to export the following reproducible evidence to `results/`:

- `story_lengths.png`, `story_lengths.csv`
- `training_history.csv`, `loss_curves.png`
- `evaluation.csv`
- `generated_stories.csv`
- `experiments.csv`, `experiment_comparison.png` and variant histories

Notebook: [lab03_tiny_transformer.ipynb](notebooks/lab03_tiny_transformer.ipynb). Architecture and utilities: [model.py](model.py).

The notebook and `model.py` provide implementation evidence. Exported charts, checkpoints and screenshots constitute execution evidence when present in the local repository.

## Performance improvement mechanisms

Causal masking prevents future-token information from leaking into predictions. Scaled multi-head attention lets the model combine information from earlier positions. Residual connections and pre-layer normalization help optimization and gradient flow. GELU enables nonlinear feature transformations. Dropout and AdamW weight decay can reduce overfitting. Gradient clipping limits extreme updates. More layers, more training data or longer training can increase learning capacity, but may require additional resources and do not guarantee better validation results. Temperature and top-k adjust sampling diversity without changing the learned model or validation loss.

## Observations and reflection

Character-level tokenization keeps the vocabulary small and avoids needing a pretrained tokenizer, but sequences are longer and the model must learn spelling and word boundaries. TinyStories provides short narrative examples with repeated language patterns, making it useful for exploring autoregressive generation on a small scale.

Training cross-entropy measures next-character prediction error, while validation loss estimates generalization to unseen stories. A decrease in training loss alone is not enough to establish improvement: validation loss, perplexity and generated samples must be considered together. A deeper model can represent more complex patterns, but greater depth or more epochs may increase runtime or overfitting. Changing the number of heads changes the attention decomposition; the effect must be assessed under a consistent evaluation protocol.

The reported checkpoint-saving issue (`NameError: model is not defined`) illustrates the importance of executing initialization and training cells before saving the model and keeping the notebook kernel state consistent. Hardware constraints also motivated the use of small experimental configurations. The available material does not establish which variant achieved the best numerical score.

A small character-level model trained for a few hundred updates may generate misspelled or incoherent text. It is not a pretrained or instruction-following chatbot.

## Learning outcomes

The practical connects character tokenization, shifted next-token targets, causal masking, multi-head attention, cross-entropy optimization, validation perplexity, autoregressive sampling, controlled experiments and checkpoint persistence into a single language-model workflow.

## Optional Gradio interface

After training and saving `models/tiny_transformer.pt`, run:

```cmd
python app.py
```

Open the local URL printed in the terminal and enter a story opening such as `Once upon a time`. The interface continues the supplied text; previous chat history is not used as context.

## Conclusion

This laboratory established an end-to-end implementation of a small causal language model, from TinyStories preprocessing to next-token training, evaluation, generation and checkpointing. The experiment design makes it possible to compare depth, attention-head count and training duration without confusing these changes with tokenization differences. The central lesson is that generation quality must be interpreted alongside validation metrics and computational cost. The small training configuration is educational rather than competitive with pretrained LLMs; no numerical ranking of experiments is asserted because the executed result files were not available for this documentation revision.

## References

- [TinyStories dataset](https://huggingface.co/datasets/roneneldan/TinyStories)
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [PyTorch documentation](https://pytorch.org/docs/stable/index.html)

---
[Return to portfolio](../README.md) · [Final reflection](../Final-Reflection.md)
