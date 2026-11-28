import faiss
import numpy as np
from utils.embeddings import get_embedding

#So yes, FAISS in your code stores only the embeddings, while self.text_chunks stores the original text. The search returns indices of matching vectors, and you use those indices to fetch the corresponding text chunks that are passed to the LLM.

class VectorStore:
    def __init__(self):
        self.index = None
        self.text_chunks = []

    def build_index(self, chunks):
        self.text_chunks = chunks

        embeddings = [get_embedding(chunk) for chunk in chunks]
        embeddings = np.array(embeddings).astype("float32")

        dimension = embeddings.shape[1]

        # L2 similarity index
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)

    def search(self, query, k=1):
        query_embedding = get_embedding(query)
        query_embedding = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query_embedding, k)

        results = []
        for idx in indices[0]:
            results.append(self.text_chunks[idx])

        return results