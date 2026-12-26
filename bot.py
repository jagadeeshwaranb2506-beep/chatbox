import csv
from pathlib import Path

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

stemmer = PorterStemmer()


def preprocess(text):
    """Lowercase, tokenize, drop punctuation and stop words, then stem."""
    words = wordpunct_tokenize(text.lower())
    return [stemmer.stem(w) for w in words if w.isalnum() and w not in ENGLISH_STOP_WORDS]


class FAQBot:
    def __init__(self, path=Path(__file__).with_name("faqs.csv")):
        with open(path, newline="", encoding="utf-8") as f:
            self.faqs = list(csv.DictReader(f))
        self.vectorizer = TfidfVectorizer(analyzer=preprocess)
        self.matrix = self.vectorizer.fit_transform(q["question"] for q in self.faqs)

    def answer(self, question, threshold=0.3):
        scores = cosine_similarity(self.vectorizer.transform([question]), self.matrix)[0]
        best = scores.argmax()
        if scores[best] < threshold:
            return "Sorry, I don't know that one. Try rephrasing your question."
        return self.faqs[best]["answer"]
