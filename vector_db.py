import json
import chromadb

# Initialize the chromadb client (local persistence)
client = chromadb.PersistentClient(path="./chroma_db")

# Create or get collection. We use the default embedding function provided by ChromaDB 
# (sentence-transformers/all-MiniLM-L6-v2) - it will download ~80mb on first run.
collection = client.get_or_create_collection(
    name="laws_collection"
)

def build_database(json_path: str):
    """Reads the JSON and inserts it into ChromaDB"""
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"File {json_path} not found.")
        return

    documents = []
    metadatas = []
    ids = []

    # Check if documents exist before adding to save time in re-runs
    existing_count = collection.count()

    for item in data:
        documents.append(item['text'])
        metadatas.append({"document": item['document'], "article": item['article']})
        ids.append(item['id'])

    if existing_count < len(documents):
        print(f"Adding/Updating {len(documents)} documents into vector database...")
        # collection.upsert instead of add so we don't duplicate on multiple runs
        collection.upsert(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        print("Database built successfully.")
    else:
        print(f"Database contains {existing_count} records. Using cached vectors.")

def query_database(query_text: str, n_results: int = 2):
    """Searches for semantically similar laws"""
    results = collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
    return results
