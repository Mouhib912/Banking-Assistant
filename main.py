import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.pdf_crawler import PDFCrawler
from src.document_processor import DocumentProcessor
from src.hybrid_search import HybridSearch
from src.router import QueryRouter

def setup_system():
    print("=" * 60)
    print("TUNISIAN BANKING AI ASSISTANT - SETUP")
    print("=" * 60)
    
    print("\n1. Crawling PDFs from configured sources...")
    crawler = PDFCrawler()
    crawler.crawl_pdfs()
    
    print("\n2. Processing PDFs with smart chunking...")
    processor = DocumentProcessor()
    chunks = processor.process_all_pdfs()
    
    print("\n3. Building ChromaDB search index...")
    search = HybridSearch()
    search.add_documents(chunks)
    
    print(f"\n4. Index contains {search.count_documents()} document chunks")
    
    print("\n" + "=" * 60)
    print("SETUP COMPLETE")
    print("=" * 60)

def interactive_mode():
    print("=" * 60)
    print("TUNISIAN BANKING AI ASSISTANT")
    print("=" * 60)
    print("\nInitializing system...")
    
    router = QueryRouter()
    
    print("\nReady! Ask me anything about Tunisian banking regulations.")
    print("Type 'exit' to quit.\n")
    
    while True:
        query = input("\nYour question: ").strip()
        
        if query.lower() in ['exit', 'quit', 'q']:
            print("Goodbye!")
            break
        
        if not query:
            continue
        
        result = router.answer(query)
        
        print("\n" + "=" * 60)
        print("ANSWER:")
        print("=" * 60)
        print(result["answer"])
        print(f"\nSource: {result['source']}")
        print("=" * 60)

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "setup":
            setup_system()
        elif sys.argv[1] == "query":
            if len(sys.argv) > 2:
                query = " ".join(sys.argv[2:])
                router = QueryRouter()
                result = router.answer(query)
                print("\nAnswer:", result["answer"])
                print(f"Source: {result['source']}")
            else:
                print("Usage: python main.py query <your question>")
        else:
            print("Usage:")
            print("  python main.py setup          - Download PDFs and build index")
            print("  python main.py query <text>   - Ask a single question")
            print("  python main.py                - Interactive mode")
    else:
        interactive_mode()

if __name__ == "__main__":
    main()
