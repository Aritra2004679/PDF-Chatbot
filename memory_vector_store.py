import faiss
import numpy as np
import os
import pickle

# CONFIG
dimension = 384
MEMORY_FOLDER = "memory_store"
INDEX_FILE = os.path.join(
    MEMORY_FOLDER,
    "memory.index"
)
MEMORY_FILE = os.path.join(
    MEMORY_FOLDER,
    "memory.pkl"
)

# CREATE FOLDER IF NOT EXISTS
os.makedirs(MEMORY_FOLDER, exist_ok=True)

# LOAD EXISTING INDEX OR CREATE NEW
if os.path.exists(INDEX_FILE):
    memory_index = faiss.read_index(
        INDEX_FILE
    )
else:
    memory_index = faiss.IndexFlatL2(
        dimension
    )

# LOAD EXISTING MEMORY STORE
if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "rb") as f:
        memory_store = pickle.load(f)
else:
    memory_store = []

# SAVE MEMORY TO DISK
def save_memory_to_disk():
    # Save FAISS index
    faiss.write_index(
        memory_index,
        INDEX_FILE
    )
    # Save memory texts
    with open(MEMORY_FILE, "wb") as f:
        pickle.dump(
            memory_store,
            f
        )

# ADD MEMORY
def add_memory(embedding, conversation):
    vector = np.array(
        [embedding],
        dtype="float32"
    )

    # Add embedding to FAISS
    memory_index.add(vector)

    # Store actual conversation
    memory_store.append(conversation)

    # Save permanently
    save_memory_to_disk()

# SEMANTIC SEARCH
def search_memory(query_embedding, top_k=3):
    if len(memory_store) == 0:
        return []
    vector = np.array(
        [query_embedding],
        dtype="float32"
    )
    distances, indices = memory_index.search(
        vector,
        top_k
    )
    results = []
    for idx in indices[0]:
        if idx < len(memory_store):
            results.append(
                memory_store[idx]
            )
    return results

# CLEAR MEMORY
def clear_memory():
    global memory_index
    global memory_store

    # Reset FAISS
    memory_index = faiss.IndexFlatL2(
        dimension
    )

    # Reset conversations
    memory_store = []

    # Save cleared state
    save_memory_to_disk()