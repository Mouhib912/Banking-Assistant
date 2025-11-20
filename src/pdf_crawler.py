import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin
import json
import time

class PDFCrawler:
    def __init__(self, config_path="config.json"):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        
        self.save_dir = self.config["paths"]["pdfs"]
        os.makedirs(self.save_dir, exist_ok=True)
    
    def crawl_pdfs(self, start_urls=None):
        if start_urls is None:
            start_urls = self.config["pdf_sources"]
        
        downloaded_count = 0
        
        for url in start_urls:
            print(f"Crawling: {url}")
            try:
                response = requests.get(url, timeout=30)
                soup = BeautifulSoup(response.text, "html.parser")
                
                for link in soup.find_all("a"):
                    href = link.get("href", "")
                    if href.endswith(".pdf"):
                        pdf_url = urljoin(url, href)
                        pdf_name = os.path.join(self.save_dir, pdf_url.split("/")[-1])
                        
                        if os.path.exists(pdf_name):
                            print(f"Skipping (already exists): {pdf_url}")
                            continue
                        
                        try:
                            print(f"Downloading: {pdf_url}")
                            pdf_data = requests.get(pdf_url, timeout=30).content
                            with open(pdf_name, "wb") as f:
                                f.write(pdf_data)
                            downloaded_count += 1
                            time.sleep(1)
                        except Exception as e:
                            print(f"Error downloading {pdf_url}: {e}")
            
            except Exception as e:
                print(f"Error crawling {url}: {e}")
        
        print(f"\nCrawling complete. Downloaded {downloaded_count} PDFs.")
        return downloaded_count

if __name__ == "__main__":
    crawler = PDFCrawler()
    crawler.crawl_pdfs()
