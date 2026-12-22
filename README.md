# Task 2 – Use Cases Mini-Lab

## Overview
This project implements four practical NLP use cases using Sentence Transformers and semantic embeddings.

## Mini-Labs

### 1. Semantic Search
- Created 15 FAQ entries.
- Tested 3 different queries.
- Retrieved the top 3 semantically similar FAQs for each query.

### 2. Duplicate Detection
- Created 12 customer complaint examples.
- Used cosine similarity to identify near-duplicate complaints.
- Selected a similarity threshold of 0.75.

### 3. Clustering
- Created 30 news headlines.
- Generated sentence embeddings.
- Applied K-Means clustering with 6 clusters.
- Assigned meaningful names to the clusters.

### 4. Recommendation System
- Created a list of 15 products.
- Generated product embeddings.
- Retrieved the top 3 products matching a user description.

## Bonus Challenge
Evaluated duplicate detection using:
- Precision
- Recall
- F1 Score

## Technologies Used
- Python 3.13
- Sentence Transformers
- Scikit-learn
- NumPy
- Pandas
- Jupyter Notebook

## Model
`all-MiniLM-L6-v2`

## How to Run

1. Install the required libraries.
2. Open `use_cases_mini_lab.ipynb` in Jupyter Notebook.
3. Run all cells sequentially.
4. Review the results of all four mini-labs and the bonus evaluation.

## Concepts Covered
- Semantic Search
- Duplicate Detection
- K-Means Clustering
- Recommendation Systems
- Precision and Recall Evaluation