import chromadb
from chromadb.utils import embedding_functions
import os
import json

class HybridSearch:
    def __init__(self, config_path="config.json"):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        
        persist_dir = os.path.join(self.config["paths"]["index"], "chroma_db")
        os.makedirs(persist_dir, exist_ok=True)
        
        self.client = chromadb.PersistentClient(path=persist_dir)
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="paraphrase-multilingual-MiniLM-L12-v2"
        )
        
        self.collection = self.client.get_or_create_collection(
            name="banking_docs",
            embedding_function=self.embedding_fn,
            metadata={"hnsw:space": "cosine"}
        )
    
    def add_documents(self, chunks):
        if not chunks:
            print("No chunks to add")
            return
        
        batch_size = 100
        for i in range(0, len(chunks), batch_size):
            batch = chunks[i:i + batch_size]
            
            self.collection.add(
                documents=[c["text"] for c in batch],
                metadatas=[{"source": c["source"], "page": c["page"]} for c in batch],
                ids=[c["chunk_id"] for c in batch]
            )
            print(f"Added batch {i//batch_size + 1}/{(len(chunks)-1)//batch_size + 1}")
        
        print(f"Successfully added {len(chunks)} chunks to collection")
    
    def search(self, query, n_results=5):
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            if not results["documents"][0]:
                return []
            
            return [
                {
                    "text": results["documents"][0][i],
                    "source": results["metadatas"][0][i]["source"],
                    "page": results["metadatas"][0][i]["page"],
                    "distance": results["distances"][0][i],
                    "confidence": 1.0 / (1.0 + results["distances"][0][i])
                }
                for i in range(len(results["documents"][0]))
            ]
        except Exception as e:
            print(f"Error during search: {e}")
            return []
    
    def count_documents(self):
        return self.collection.count()

if __name__ == "__main__":
    search = HybridSearch()
    print(f"Total documents in collection: {search.count_documents()}")
    
    results = search.search("KYC requirements", n_results=3)
    for r in results:
        print(f"\nSource: {r['source']} (Page {r['page']})")
        print(f"Confidence: {r['confidence']:.2f}")
        print(f"Text: {r['text'][:200]}...")
