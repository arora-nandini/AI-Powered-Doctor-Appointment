from sentence_transformers import SentenceTransformer

# lighter model
model = SentenceTransformer('paraphrase-MiniLM-L3-v2')

def get_embedding(text):
    return model.encode(text)


#"I chose paraphrase-MiniLM-L3-v2 because it provides a good balance between speed and accuracy. Since the application generates embeddings during API requests, using a lightweight model helps reduce latency while still capturing sentence meaning effectively."
