# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

**Module:** PUSL 3205 – Large Language Models and Generative AI  
**Environment:** Python, VS Code and Jupyter Notebook  
**Task:** Binary sentiment classification using conventional NLP and machine learning

## 1. Objective

Develop an end-to-end text classification workflow that converts unstructured reviews into numerical features and predicts positive or negative sentiment. The practical establishes a baseline for understanding language processing before progressing to neural language models.

## 2. Dataset and technologies

The [UCI Sentiment Labelled Sentences dataset](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences) contains short labelled reviews from three domains. The supplied files are `amazon_cells_labelled.txt`, `imdb_labelled.txt` and `yelp_labelled.txt`. Each record contains a sentence and a binary label: `0` represents negative sentiment and `1` represents positive sentiment. The implementation adds a `source` column to preserve the origin of each record. The original dataset is designed to contain 1,000 labelled sentences per source; the actual loaded row count depends on parsing and cleaning.

| Technology | Purpose |
|---|---|
| Pandas, NumPy | Loading, cleaning and manipulating data |
| Regular expressions | Text normalization |
| Scikit-learn | Feature extraction, classification and evaluation |
| Matplotlib, Seaborn | Exploratory analysis and result visualization |
| VS Code, Jupyter | Reproducible development and experimentation |

## 3. Tasks and implementation

### 3.1 Load and preprocess the dataset

Read the three tab-separated files with the columns `sentence` and `label`, add the source field, and concatenate the resulting DataFrames. Preserve the original sentence for comparison and create a cleaned-text column. Convert text to lowercase, replace unnecessary punctuation and characters, and normalize repeated whitespace. Avoid discarding sentiment-bearing negation such as `not`.

```python
import re

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()
```

This representative preprocessing function illustrates the workflow. For example, `Great service!!!` becomes `great service`. The example is explanatory rather than an executed prediction.

### 3.2 Exploratory data analysis

Inspect the class distribution, source distribution, positive and negative examples, and frequent words using word counts. Compare original and cleaned reviews to check that useful sentiment signals remain. Visualizations of class balance and frequent words help identify domain-specific vocabulary and possible imbalances.

### 3.3 Split and vectorize the text

Use a reproducible train/test split with a fixed random seed (`42` in the supplied script). Fit `CountVectorizer` on training text only and transform the test text with the same vocabulary. Bag of Words (BoW) represents a document by token counts without retaining full word order. TF-IDF is a related weighting method that reduces the influence of very common words; the explicit Lab 01 task is BoW classification.

### 3.4 Train and compare models

Logistic Regression predicts binary sentiment using a linear decision function. Linear SVM (`LinearSVC`) learns a separating boundary in sparse text-feature space. Both are appropriate baselines for high-dimensional text representations. The models are trained on the same training partition and evaluated on the same held-out partition to make comparison meaningful.

```mermaid
flowchart LR
    A[Labelled reviews] --> B[Clean text]
    B --> C[Train and test split]
    C --> D[Bag of Words]
    D --> E[Logistic Regression and Linear SVM]
    E --> F[Held-out evaluation]
    F --> G[New sentence predictions]
```

## 4. Results and evidence

The data loading workflow and model evaluation code are documented in the notebook/script. The available evidence does not include verified executed accuracy, precision, recall or F1 values. Accordingly, this report explains the comparison without presenting fabricated scores.

| Metric | Interpretation |
|---|---|
| Accuracy | Correct predictions divided by total predictions |
| Precision | True positives divided by predicted positives |
| Recall | True positives divided by actual positives |
| F1-score | Harmonic mean of precision and recall |
| Confusion matrix | Counts true negatives, false positives, false negatives and true positives |

Reference examples for the new-sentence test include `The product works perfectly` (positive) and `The service was disappointing` (negative). These are intended semantic labels, not recorded classifier outputs. Ambiguous or sarcastic sentences such as `Great, another broken device` illustrate the limits of a word-count model.

Implementation evidence is organized under `notebooks/`, the Python script and the `results/` and `screenshots/` directories when generated. The workflow exports model-comparison and new-sentence prediction results; the executed output files are the appropriate source for numerical metrics.

## 5. Observations and reflection

The practical demonstrates that a traditional classifier cannot consume raw language directly: text normalization and numerical representation are essential. BoW can learn useful associations between words and sentiment, but it loses context and word order, making negation, ambiguity and sarcasm difficult. The choice of vectorizer and preprocessing affects what the classifier can learn. Comparing multiple models using identical partitions and metrics is more informative than relying on accuracy alone.

During development, the text-cleaning function and column naming caused execution errors. Resolving the undefined `clean_text` function and checking DataFrame column names reinforced the importance of executing preprocessing steps in sequence and inspecting the data schema. A fixed random seed improves repeatability, and fitting the vectorizer only on training data avoids test-set leakage.

## 6. Learning outcomes

- Load and combine labelled text datasets while preserving source information.
- Perform text normalization and exploratory text analysis.
- Convert text into sparse BoW features and understand TF-IDF weighting.
- Train Logistic Regression and Linear SVM sentiment classifiers.
- Interpret classification metrics and confusion matrices.
- Recognize the limitations of traditional text representations and the importance of reproducible evaluation.

## 7. Conclusion

Lab 01 established a foundation in practical NLP through the complete supervised-learning pipeline of loading, preprocessing, vectorization, training and evaluation. The use of linear classifiers demonstrates how conventional machine learning can solve a binary text-classification problem with relatively modest computational requirements. Its limitations in understanding context motivate the use of more expressive representations and Transformer-based models in subsequent laboratories. Numerical performance is not asserted without the corresponding executed evaluation artifacts.

## References

- PUSL 3205 Lab Sheet 1 – Sentiment Analysis Using Traditional Machine Learning.
- [UCI Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences)
- [Scikit-learn text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction)
- [Scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)

---
[Return to portfolio](../README.md) · [Final reflection](../Final-Reflection.md)
