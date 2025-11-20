from pypdf import PdfReader
import os
import json

class PDFExtractor:
    def __init__(self, config_path="config.json"):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        
        self.pdf_dir = self.config["paths"]["pdfs"]
        self.out_dir = self.config["paths"]["texts"]
        os.makedirs(self.out_dir, exist_ok=True)
    
    def extract_text_from_pdfs(self):
        extracted_count = 0
        
        if not os.path.exists(self.pdf_dir):
            print(f"PDF directory not found: {self.pdf_dir}")
            return 0
        
        pdf_files = [f for f in os.listdir(self.pdf_dir) if f.endswith(".pdf")]
        
        if not pdf_files:
            print(f"No PDF files found in {self.pdf_dir}")
            return 0
        
        for filename in pdf_files:
            pdf_path = os.path.join(self.pdf_dir, filename)
            txt_path = os.path.join(self.out_dir, filename + ".txt")
            
            if os.path.exists(txt_path):
                print(f"Skipping (already extracted): {filename}")
                continue
            
            try:
                print(f"Extracting text from: {filename}")
                reader = PdfReader(pdf_path)
                text = ""
                
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write(text)
                
                extracted_count += 1
            
            except Exception as e:
                print(f"Error extracting {filename}: {e}")
        
        print(f"\nExtraction complete. Processed {extracted_count} PDFs.")
        return extracted_count

if __name__ == "__main__":
    extractor = PDFExtractor()
    extractor.extract_text_from_pdfs()
