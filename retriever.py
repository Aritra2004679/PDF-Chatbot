from langchain_community.vectorstores import FAISS

def build_vector_store(chunks, embedding_model):
    return FAISS.from_texts(chunks, embedding_model)

def retrieve_docs(vector_db, query, k=6):
    return vector_db.similarity_search(query, k=k)