import os
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import pickle

class FAISSIndex:
    def __init__(self, config_path="config.json"):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        
        self.texts_dir = self.config["paths"]["texts"]
        self.index_dir = self.config["paths"]["index"]
        os.makedirs(self.index_dir, exist_ok=True)
        
        self.index_path = os.path.join(self.index_dir, "faiss.index")
        self.metadata_path = os.path.join(self.index_dir, "metadata.pkl")
        
        print("Loading sentence transformer model...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
        self.index = None
        self.metadata = []
    
    def build_index(self):
        if not os.path.exists(self.texts_dir):
            print(f"Texts directory not found: {self.texts_dir}")
            return False
        
        txt_files = [f for f in os.listdir(self.texts_dir) if f.endswith(".txt")]
        
        if not txt_files:
            print(f"No text files found in {self.texts_dir}")
            return False
        
        print(f"Building index from {len(txt_files)} documents...")
        
        all_texts = []
        all_metadata = []
        
        for filename in txt_files:
            file_path = os.path.join(self.texts_dir, filename)
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
            
            chunks = self._chunk_text(text, chunk_size=500)
            
            for i, chunk in enumerate(chunks):
                all_texts.append(chunk)
                all_metadata.append({
                    "filename": filename,
                    "chunk_id": i,
                    "text": chunk
                })
        
        print(f"Encoding {len(all_texts)} text chunks...")
        embeddings = self.model.encode(all_texts, show_progress_bar=True)
        
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings.astype('float32'))
        self.metadata = all_metadata
        
        faiss.write_index(self.index, self.index_path)
        with open(self.metadata_path, "wb") as f:
            pickle.dump(self.metadata, f)
        
        print(f"Index built successfully with {len(all_texts)} chunks.")
        return True
    
    def load_index(self):
        if not os.path.exists(self.index_path):
            print("Index not found. Please build the index first.")
            return False
        
        self.index = faiss.read_index(self.index_path)
        with open(self.metadata_path, "rb") as f:
            self.metadata = pickle.load(f)
        
        print(f"Index loaded with {len(self.metadata)} chunks.")
        return True
    
    def search(self, query, top_k=5):
        if self.index is None:
            if not self.load_index():
                return []
        
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(query_embedding.astype('float32'), top_k)
        
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx < len(self.metadata):
                result = self.metadata[idx].copy()
                result["distance"] = float(dist)
                result["confidence"] = 1.0 / (1.0 + dist)
                results.append(result)
        
        return results
    
    def _chunk_text(self, text, chunk_size=500):
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        
        return chunks

if __name__ == "__main__":
    indexer = FAISSIndex()
    indexer.build_index()
