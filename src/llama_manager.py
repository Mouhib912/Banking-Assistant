import json
import os
from dotenv import load_dotenv
import requests

class LlamaManager:
    def __init__(self, config_path="config.json"):
        load_dotenv()
        with open(config_path, "r") as f:
            self.config = json.load(f)
        
        self.model_name = self.config["model"]["name"]
        self.model_type = self.config["model"].get("type", "ollama")
        self.max_length = self.config["model"]["max_length"]
        self.temperature = self.config["model"]["temperature"]
        self.ollama_host = os.getenv("OLLAMA_HOST", "http://ollama:11434")
        
        print(f"Using Ollama with model: {self.model_name}")
    
    def load_model(self):
        print(f"Checking Ollama connection and model availability...")
        
        try:
            response = requests.get(f"{self.ollama_host}/api/tags")
            if response.status_code == 200:
                models = response.json().get("models", [])
                model_names = [m["name"] for m in models]
                
                if self.model_name in model_names or f"{self.model_name}:latest" in model_names:
                    print(f"Model {self.model_name} is ready.")
                    return True
                else:
                    print(f"Model {self.model_name} not found locally.")
                    print(f"Available models: {model_names}")
                    print(f"\nTo pull the model, run on your host machine:")
                    print(f"  ollama pull {self.model_name}")
                    return False
            else:
                print(f"Cannot connect to Ollama at {self.ollama_host}")
                print("\nMake sure Ollama is running on your host machine:")
                print("  Windows: Download from https://ollama.com/download")
                print("  Then run: ollama serve")
                return False
        
        except Exception as e:
            print(f"Error connecting to Ollama: {e}")
            print("\nMake sure Ollama is installed and running on your host machine.")
            return False
    
    def generate_response(self, prompt, context=""):
        if not self.load_model():
            return "Model not available. Please pull the model with: ollama pull " + self.model_name
        
        system_prompt = """You are a helpful AI assistant for Tunisian bankers. You provide accurate information about banking regulations, AML/CFT compliance, KYC procedures, and Tunisian banking laws. Always answer in a professional manner."""
        
        full_prompt = system_prompt + "\n\n"
        
        if context:
            full_prompt += f"Context from documents:\n{context}\n\n"
        
        full_prompt += f"Question: {prompt}\n\nAnswer:"
        
        print("Generating response with Ollama (this may take 30-60 seconds)...")
        
        try:
            response = requests.post(
                f"{self.ollama_host}/api/generate",
                json={
                    "model": self.model_name,
                    "prompt": full_prompt,
                    "stream": False,
                    "options": {
                        "temperature": self.temperature,
                        "num_predict": self.max_length
                    }
                },
                timeout=300
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "No response generated.")
            else:
                return f"Error: Unable to generate response (status {response.status_code})"
        
        except requests.exceptions.Timeout:
            return "Request timed out. The model might be processing. Try a shorter query or increase timeout."
        except requests.exceptions.ConnectionError as e:
            return f"Cannot connect to Ollama. Make sure the container is running: {e}"
        except Exception as e:
            return f"Error generating response: {e}"

if __name__ == "__main__":
    llm = LlamaManager()
    response = llm.generate_response("What is AML compliance?")
    print(response)
