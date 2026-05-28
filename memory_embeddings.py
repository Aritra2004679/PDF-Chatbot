from embeddings import load_embedding_model

# Load existing embedding model
embedding_model = load_embedding_model()

# Generate embedding
def generate_embedding(text):

    embedding = embedding_model.embed_query(text)

    return embedding

