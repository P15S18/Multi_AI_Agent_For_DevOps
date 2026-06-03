# -----------------------------------------------
# This code is implementing a simple Vector Memory System for your AI Agent.

# Your AI agent is now doing:

# User Conversation
#       ↓
# Convert text → Vector Embedding
#       ↓
# Store inside ChromaDB
#       ↓
# Later retrieve semantically similar memories

# Now let’s understand line by line.

# -----------------------------------------------

__import__('pysqlite3')
import sys

sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')
import chromadb
from sentence_transformers import SentenceTransformer

# Create local chroma DB
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="ai_agent_memory"
)

# Embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    local_files_only=True
)


def store_memory(text):

    embedding = embedding_model.encode(text).tolist()

    collection.add(
        documents=[text],
        embeddings=[embedding],
        ids=[str(hash(text))]
    )


def search_memory(query, top_k=3):

    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]