import json
from src.hybrid_search import HybridSearch
from src.brave_search import BraveSearch
from src.llama_manager import LlamaManager

class QueryRouter:
    def __init__(self, config_path="config.json"):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        
        self.confidence_threshold = self.config["search"]["confidence_threshold"]
        self.top_k = self.config["search"]["top_k"]
        
        self.pdf_search = HybridSearch(config_path)
        self.web_search = BraveSearch()
        self.llm = LlamaManager(config_path)
        
        print("Initializing query router...")
    
    def answer(self, query):
        print(f"\nProcessing query: {query}")
        print("-" * 50)
        
        print("Searching local PDF documents...")
        pdf_results = self.pdf_search.search(query, n_results=self.top_k)
        
        if pdf_results and pdf_results[0]["confidence"] > self.confidence_threshold:
            print(f"Found relevant content in PDFs (confidence: {pdf_results[0]['confidence']:.2f})")
            context = self._build_context_from_pdfs(pdf_results)
            return self._generate_answer(query, context, source="PDF")
        
        print("PDF confidence too low. Searching the web...")
        web_results = self.web_search.search(query, count=3)
        
        if web_results:
            print(f"Found {len(web_results)} web results.")
            context = self._build_context_from_web(web_results)
            return self._generate_answer(query, context, source="Web")
        
        print("No results found. Generating answer from model knowledge...")
        return self._generate_answer(query, "", source="Model")
    
    def _build_context_from_pdfs(self, results):
        context_parts = []
        for i, result in enumerate(results[:3], 1):
            context_parts.append(f"Source {i} (from {result['source']} page {result['page']}):\n{result['text']}")
        return "\n\n".join(context_parts)
    
    def _build_context_from_web(self, results):
        context_parts = []
        for i, result in enumerate(results, 1):
            context_parts.append(f"Source {i}: {result['title']}\n{result['description']}\nURL: {result['url']}")
        return "\n\n".join(context_parts)
    
    def _generate_answer(self, query, context, source):
        print(f"\nGenerating answer using {source} information...")
        response = self.llm.generate_response(query, context)
        
        return {
            "answer": response,
            "source": source,
            "context": context
        }

if __name__ == "__main__":
    router = QueryRouter()
    result = router.answer("What are the KYC requirements for opening a bank account in Tunisia?")
    print("\n" + "=" * 50)
    print("ANSWER:")
    print(result["answer"])
    print(f"\nSource: {result['source']}")
