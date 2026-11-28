import re
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv('books.csv')
df = df.dropna(subset=['title', 'description']).drop_duplicates(subset=['title']).reset_index(drop=True)

print(f"Loaded {len(df)} unique books with descriptions.")

def preprocess_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

df['clean_description'] = df['description'].apply(preprocess_text)

tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df['clean_description'])

print(f"TF-IDF Matrix shape: {tfidf_matrix.shape}")

similarity_matrix = cosine_similarity(tfidf_matrix)

print("\nSample of the Cosine Similarity Matrix (first 5x5 books):")
print(np.round(similarity_matrix[:5, :5], 4))

def get_similar_books(book_title, top_n=3):
    matches = df[df['title'].str.contains(book_title, case=False, na=False)]
    if matches.empty:
        print(f"\nBook '{book_title}' not found.")
        return
    
    idx = matches.index[0]
    selected_book = df.loc[idx]
    
    sim_scores = list(enumerate(similarity_matrix[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:top_n+1]
    
    print("\n" + "=" * 60)
    print(f"SELECTED BOOK: {selected_book['title']} (by {selected_book['authors']})")
    print(f"Categories: {selected_book['categories']}")
    print(f"Description: {selected_book['description'][:200]}...")
    print("-" * 60)
    print("MOST SIMILAR BOOKS:")
    
    for i, score in sim_scores:
        rec = df.loc[i]
        print(f"\n-> {rec['title']} (by {rec['authors']})")
        print(f"   Cosine Similarity Score: {score:.4f}")
        print(f"   Categories: {rec['categories']}")
        print(f"   Description: {rec['description'][:200]}...")
    print("=" * 60)

get_similar_books("Harry Potter and the Chamber of Secrets", top_n=3)