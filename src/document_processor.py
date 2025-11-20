from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
import os
import json

class DocumentProcessor:
    def __init__(self, config_path="config.json"):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        
        self.pdf_dir = self.config["paths"]["pdfs"]
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ".", " ", ""]
        )
    
    def process_pdf(self, pdf_path):
        reader = PdfReader(pdf_path)
        chunks = []
        filename = os.path.basename(pdf_path)
        
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text.strip():
                page_chunks = self.splitter.split_text(text)
                
                for i, chunk in enumerate(page_chunks):
                    chunks.append({
                        "text": chunk,
                        "source": filename,
                        "page": page_num + 1,
                        "chunk_id": f"{filename}_p{page_num+1}_c{i}"
                    })
        
        return chunks
    
    def process_all_pdfs(self):
        if not os.path.exists(self.pdf_dir):
            print(f"PDF directory not found: {self.pdf_dir}")
            return []
        
        pdf_files = [f for f in os.listdir(self.pdf_dir) if f.endswith(".pdf")]
        
        if not pdf_files:
            print(f"No PDF files found in {self.pdf_dir}")
            return []
        
        all_chunks = []
        print(f"Processing {len(pdf_files)} PDFs...")
        
        for filename in pdf_files:
            pdf_path = os.path.join(self.pdf_dir, filename)
            try:
                print(f"Processing: {filename}")
                chunks = self.process_pdf(pdf_path)
                all_chunks.extend(chunks)
            except Exception as e:
                print(f"Error processing {filename}: {e}")
        
        print(f"Processed {len(all_chunks)} chunks from {len(pdf_files)} PDFs.")
        return all_chunks

if __name__ == "__main__":
    processor = DocumentProcessor()
    chunks = processor.process_all_pdfs()
    print(f"Total chunks: {len(chunks)}")
