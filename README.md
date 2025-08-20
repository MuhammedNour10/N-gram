# Bigram Text Predictor

**Bigram Text Predictor** is a next-word prediction model using **N-gram (Bigram)** with **Laplace Smoothing** and an interactive interface built with **Streamlit**.

---

## 📝 Project Description

This project allows you to input a single word, and the model predicts the most likely next word based on training text data. The model:

- Uses **Bigram** (pairs of consecutive words).  
- Applies **Laplace Smoothing** to handle unseen word pairs.  
- Includes an interactive **Streamlit interface** for easy experimentation.

---

## ⚡ Features

- Predicts the next word for a given input word.  
- Text preprocessing (cleaning, lowercasing, tokenization).  
- Easily extensible to **Trigram or higher N-grams** for improved accuracy.  
- Simple and interactive user interface using **Streamlit**.

---

## 🛠️ Requirements

- Python >= 3.8  
- Python libraries:
  - `streamlit`

Install dependencies with:

```bash
pip install streamlit
