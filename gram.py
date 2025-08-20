import re
from collections import defaultdict
import streamlit as st


# --------------------------
# Step 1: جمع ومعالجة النصوص
# --------------------------
def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    words = text.split()
    return words


# مثال نص للتجربة
text_data = """
Hello world, this is a simple example of a bigram text predictor.
This predictor will try to guess the next word based on the previous one.
The more data you have, the better the predictions will be.
"""

words = preprocess(text_data)

# --------------------------
# Step 2: بناء Bigram
# --------------------------
bigrams = defaultdict(lambda: defaultdict(int))
for i in range(len(words) - 1):
    w1, w2 = words[i], words[i + 1]
    bigrams[w1][w2] += 1

# --------------------------
# Step 3: حساب الاحتمالات مع Laplace Smoothing
# --------------------------
vocab = set(words)
bigram_prob = {}

for w1, w2_counts in bigrams.items():
    total_count = sum(w2_counts.values()) + len(vocab)
    bigram_prob[w1] = {w2: (w2_counts.get(w2, 0) + 1) / total_count for w2 in vocab}


# --------------------------
# Step 4: دالة التنبؤ بالكلمة التالية
# --------------------------
def predict_next(word, bigram_prob):
    word = word.lower()
    if word in bigram_prob:
        next_word = max(bigram_prob[word], key=bigram_prob[word].get)
        return next_word
    else:
        return None


# --------------------------
# Step 5: واجهة Streamlit
# --------------------------
st.title("Bigram Text Predictor")

word_input = st.text_input("Enter a word:")

if word_input:
    next_word = predict_next(word_input, bigram_prob)
    if next_word:
        st.success(f"Next word prediction: {next_word}")
    else:
        st.warning("No prediction available for this word.")
