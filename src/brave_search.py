import requests
import os
from dotenv import load_dotenv

class BraveSearch:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("BRAVE_API_KEY")
        self.base_url = "https://api.search.brave.com/res/v1/web/search"
    
    def search(self, query, count=5, lang="fr"):
        if not self.api_key:
            return []
        
        try:
            response = requests.get(
                self.base_url,
                headers={
                    "Accept": "application/json",
                    "X-Subscription-Token": self.api_key
                },
                params={
                    "q": query,
                    "count": count,
                    "search_lang": lang
                },
                timeout=10
            )
            response.raise_for_status()
            
            return [
                {
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "description": item.get("description", "")
                }
                for item in response.json().get("web", {}).get("results", [])
            ]
        
        except requests.exceptions.RequestException:
            return []
