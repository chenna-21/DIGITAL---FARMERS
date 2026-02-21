import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health Check: {response.json()}")
    except Exception as e:
        print(f"Health Check Failed: {e}")

def test_upload():
    try:
        with open("sample_data.txt", "r") as f:
            content = f.read()
            
        payload = {
            "content": content,
            "metadata": {"source": "sample_data.txt"}
        }
        
        response = requests.post(f"{BASE_URL}/upload", json=payload)
        print(f"Upload Status: {response.json()}")
    except Exception as e:
        print(f"Upload Failed: {e}")

def test_chat(query="What is the best time to sow wheat?"):
    try:
        payload = {"query": query}
        response = requests.post(f"{BASE_URL}/chat", json=payload)
        print(f"Chat Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Chat Failed: {e}")

if __name__ == "__main__":
    print("Testing Backend APIs...")
    test_health()
    # test_upload() # Optional, depends on file existence and needs
    test_chat()
