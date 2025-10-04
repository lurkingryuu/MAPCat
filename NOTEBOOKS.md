# Notebook Documentation

This document provides detailed information about each notebook in this repository and their role in the MAPCat implementation.

## Notebook Overview

### 1. cbac-edocs.ipynb
**Purpose:** Main implementation of Hybrid Collaborative Filtering (HCF) for the e-Docs dataset

**Key Components:**
- Data loading and preprocessing from `datasets/edocs/access_log.csv`
- Stopword removal using NLTK
- TF-IDF vectorization with SVD dimensionality reduction (10 components)
- BERT embeddings for condition attributes
- Neural network architecture:
  - Embedding layers (dimension: 8)
  - Dense layer with 128 ReLU units
  - Dropout (0.5) for regularization
  - Linear output activation
- KMeans clustering (k=7) for initial categorization
- User-resource interaction modeling

**Expected Outputs:**
- User categories visualization
- Cluster analysis plots
- Initial categorization before validation

**Related Paper Sections:** Section 4.1 (Initial Categorisation using NLP), Figure 1 (MAPCat Architecture)

---

### 2. cbac-large-bank.ipynb
**Purpose:** HCF implementation for the Large Bank dataset with scalability analysis

**Key Components:**
- Similar architecture to cbac-edocs.ipynb
- Loads data from `datasets/large_bank/access_log.csv` and `policy.csv`
- Implements Phase I (NLP categorization) and Phase II (validation)
- Mismatch detection and resolution
- Comparative analysis across different dataset sizes (5K, 7K, 10K logs)

**Expected Outputs:**
- Clustering visualizations (Doc2Vec vs HCF)
- Mismatch count analysis
- User category distribution
- Final vs initial category comparison

**Related Paper Sections:** Section 4.2 (Validation), Table 2 (Comparison results), Figures 2-3 (Cluster visualizations)

---

### 3. cbac-coll-filt-final.ipynb
**Purpose:** Collaborative filtering baseline implementation

**Key Components:**
- Installs required packages (gensim, num2words, nltk)
- Basic collaborative filtering without hybrid features
- Serves as a comparison baseline for the HCF approach
- Simpler model architecture

**Expected Outputs:**
- Baseline categorization results
- Performance metrics for comparison

**Related Paper Sections:** Section 5 (Experimental Results), used for baseline comparison

---

### 4. nlp-doc2vec-cbac.ipynb
**Purpose:** Doc2Vec-based categorization approach (comparison method)

**Key Components:**
- Amazon Books dataset loading (for initial testing)
- Doc2Vec model training using Gensim
- Document embedding generation
- Text preprocessing:
  - Lowercasing
  - Stopword removal
  - Tokenization
  - Simple preprocessing
- KMeans clustering on Doc2Vec embeddings
- PCA for visualization

**Expected Outputs:**
- Doc2Vec embeddings
- Cluster visualizations
- Category assignments

**Related Paper Sections:** Section 4.1 (mentions Doc2Vec as alternative method), Table 2 (Doc2Vec comparison column)

---

## Running the Notebooks

### Prerequisites
```bash
# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('stopwords'); nltk.download('punkt')"
```

### Execution Order

For reproducing paper results:

1. **Start with comparison method:**
   ```
   nlp-doc2vec-cbac.ipynb
   ```

2. **Run e-Docs experiments:**
   ```
   cbac-edocs.ipynb
   ```

3. **Run Large Bank experiments:**
   ```
   cbac-large-bank.ipynb
   ```

4. **Optional baseline:**
   ```
   cbac-coll-filt-final.ipynb
   ```

### Dataset Configuration

Each notebook can be configured for different dataset sizes:

```python
NUM_ACCESS_RECORDS = 5000  # Try 5000, 7000, 10000
df = df[:NUM_ACCESS_RECORDS]
```

### Key Parameters

**KMeans Clustering:**
- `k=7` (initial categories, chosen via silhouette analysis)

**Neural Network:**
- Embedding dimension: 8
- Dense layer: 128 units with ReLU
- Dropout rate: 0.5
- TF-IDF components (after SVD): 10

**Doc2Vec (if used):**
- Vector size: typically 100-300
- Window size: varies by implementation
- Min count: 2
- Epochs: 40

---

## Expected Results

### Phase I (Initial Categorization)
- 7 initial user categories
- 7 initial resource categories
- Visual cluster separation in PCA-reduced space

### Phase II (After Validation)
- 30-40 final user categories (varies by dataset size)
- 0 mismatches (all eliminated through refinement)
- Clear ARCA relations between categories

### Performance Metrics
- Mismatch counts (should decrease to 0 after Phase II)
- Category count evolution (initial → final)
- Cluster separation quality (visual inspection)

---

## Troubleshooting

**Issue:** NLTK stopwords not found
```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

**Issue:** TensorFlow/Keras compatibility
- Ensure compatible versions (TensorFlow >= 2.8.0)
- Check CUDA drivers if using GPU

**Issue:** Memory errors with large datasets
- Reduce `NUM_ACCESS_RECORDS`
- Increase batch size
- Use data generators

**Issue:** Gensim Doc2Vec model training slow
- Reduce epochs
- Use smaller vector dimensions
- Enable multiprocessing

---

## Notebook Outputs

Generated files (not included in repository):
- `user_data_fin.csv` - Processed user data
- `resource_data_fin.csv` - Processed resource data
- `transaction_df.csv` - User-resource transactions
- Model checkpoints (`.h5` files)
- Cluster visualization plots

These files can be regenerated by running the notebooks.
<!-- 
---

## Citation

When using specific notebooks, please cite the paper:

```bibtex
@inproceedings{yelisetty2025mapcat,
  title={Mining Attribute-based Access Control Policies via Categorisation},
  author={Yelisetty, Karthikeya S M and Madkaikar, Gaurav and 
          Bamberger, Anna and Fern{\'a}ndez, Maribel and Sural, Shamik},
  booktitle={Nordic Conference on Secure IT Systems (NordSec)},
  year={2025}
}
```
 -->
