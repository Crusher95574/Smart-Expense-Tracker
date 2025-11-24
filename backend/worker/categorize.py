# categorize.py - simple sentence-transformers based category assigner
from sentence_transformers import SentenceTransformer
import numpy as np
import os

# Load a small, fast model
_model = None
_cat_centroids = None

def load_model(model_name="all-MiniLM-L6-v2"):
    global _model, _cat_centroids
    if _model is None:
        _model = SentenceTransformer(model_name)
    # pre-define categories and example phrases
    categories = {
        "Groceries": ["supermarket", "grocery store", "groceries", "whole foods"],
        "Dining": ["restaurant", "dinner", "lunch", "cafe", "takeout"],
        "Transport": ["uber", "taxi", "gas", "fuel", "bus", "metro", "cab"],
        "Subscriptions": ["netflix", "spotify", "subscription", "membership"],
        "Utilities": ["electricity bill", "internet bill", "water bill"]
    }
    # compute centroids
    _cat_centroids = {}
    for cat, texts in categories.items():
        emb = _model.encode(texts)
        _cat_centroids[cat] = np.mean(emb, axis=0)
    return _model, _cat_centroids

def classify(text: str):
    global _model, _cat_centroids
    if _model is None or _cat_centroids is None:
        load_model()
    vec = _model.encode([text])[0]
    best = None
    best_score = -1.0
    for cat, centroid in _cat_centroids.items():
        sim = np.dot(vec, centroid) / (np.linalg.norm(vec) * np.linalg.norm(centroid))
        if sim > best_score:
            best_score = sim
            best = cat
    return best, float(best_score)
