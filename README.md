# MAPCat: Mining ABAC Policies via Categorisation

This repository contains the implementation and experimental artifacts for the paper **"Mining Attribute-based Access Control Policies via Categorisation"** published at NordSec 2025.

## Overview

MAPCat is a two-phase policy mining algorithm that derives ABAC (Attribute-Based Access Control) policies from access logs using a category-based metamodel. The approach combines Natural Language Processing techniques with log-based validation to generate compact and interpretable policies.

## Repository Structure

```
nordsec25_repository/
├── notebooks/          # Jupyter notebooks with implementations
├── datasets/          # Access log datasets
├── figures/           # Experimental results visualizations
├── NOTEBOOKS.md       # Notebook documentation
├── requirements.txt   # Requirements for the project
├── LICENSE            # License for the project
└── README.md          # This file
```

## Notebooks

### Main Implementations

1. **cbac-edocs.ipynb**
   - Hybrid Collaborative Filtering (HCF) implementation for e-Docs dataset
   - Uses BERT embeddings + TF-IDF for categorization
   - Implements the neural network model architecture described in the paper

2. **cbac-large-bank.ipynb**
   - HCF implementation for Large Bank dataset
   - Demonstrates scalability across different dataset sizes
   - Includes mismatch analysis and validation steps

3. **cbac-coll-filt-final.ipynb**
   - Collaborative filtering baseline implementation
   - Comparison method for performance evaluation

4. **nlp-doc2vec-cbac.ipynb**
   - Doc2Vec-based categorization approach
   - Baseline comparison method mentioned in the paper
   - Uses Gensim library for document embeddings

## Datasets

The datasets are derived from real-world natural language access control policies described in the STAPL paper (Decat et al., 2014):

### e-Docs Dataset (`datasets/edocs/`)
- Multi-tenant e-document processing application
- **Attributes:**
  - Principals: role, department, tenancy identifier, seniority
  - Resources: document type, owner business unit, confidentiality label, tenant identifier
  - Environment: time-of-day, network zone
- **Actions:** view, edit, sign, etc.
- ~10,000 access log entries

### Large Bank Dataset (`datasets/large_bank/`)
- Large financial institution access control scenario
- Similar attribute structure to e-Docs
- Includes policy.csv with ground truth policies
- ~10,000 access log entries

## Figures

The `figures/` directory contains visualizations of experimental results:

- `edocs_kmeans.png` - Doc2Vec clustering results for e-Docs
- `edocs_kmeans_bert.png` - HCF clustering results for e-Docs
- `large_bank_kmeans.png` - HCF clustering results for Large Bank
- `large_bank_kmeans_doc2vec.png` - Doc2Vec clustering results for Large Bank
- `edocs_model_architecture.png` - Neural network architecture for e-Docs
- `large_bank_model_architecture.png` - Neural network architecture for Large Bank

## Requirements

```bash
pip install numpy pandas scikit-learn tensorflow keras nltk gensim tqdm matplotlib
```

### NLTK Data
```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

## Usage

### Phase I: Initial Categorization using NLP

```python
# Load and preprocess data
df = pd.read_csv('datasets/edocs/access_log.csv')

# Apply Doc2Vec or HCF for initial categorization
# See individual notebooks for detailed implementation
```

### Phase II: Validation and Refinement

```python
# Validate categorization using access logs
# Identify and resolve mismatches
# Generate final C-ABAC policy (PCA, RCA, ARCA relations)
```

## Key Results

- **HCF vs Doc2Vec Comparison:** HCF generally produces fewer mismatches at smaller scales but shows more dynamic behavior as dataset size increases
- **Mismatch Elimination:** Phase II validation successfully eliminates all mismatches through category refinement
- **Category Counts:** Typically 7 initial categories expanding to 30-40 final categories after validation

<!-- ## Citation

If you use this code or datasets, please cite:

```bibtex
@inproceedings{yelisetty2025mapcat,
  title={Mining Attribute-based Access Control Policies via Categorisation},
  author={Yelisetty, Karthikeya S M and Madkaikar, Gaurav and Bamberger, Anna and Fern{\'a}ndez, Maribel and Sural, Shamik},
  booktitle={Nordic Conference on Secure IT Systems (NordSec)},
  year={2025}
}
``` -->

## Authors

- Karthikeya S M Yelisetty (IIT Kharagpur)
- Gaurav Madkaikar (IIT Kharagpur)
- Anna Bamberger (King's College London)
- Maribel Fernández (King's College London)
- Shamik Sural (IIT Kharagpur)

## Contact

For questions or issues, please contact: 
   - [yk553@kgpian.iitkgp.ac.in](mailto:yk553@kgpian.iitkgp.ac.in)
   - [yelisettikarthik0@gmail.com](mailto:yelisettikarthik0@gmail.com)

