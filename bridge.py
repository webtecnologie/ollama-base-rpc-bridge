import os
import json
import requests
from web3 import Web3

BASE_RPC_URL = os.getenv("BASE_RPC_URL", "https://mainnet.base.org")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://host.docker.internal:11434")

# Connect to Base Mainnet
w3 = Web3(Web3.HTTPProvider(BASE_RPC_URL))

def get_latest_block():
    return w3.eth.block_number

def query_ollama(prompt, context):
    """
    RAG integration: Sends on-chain context to the local Ollama LLM
    """
    url = f"{OLLAMA_HOST}/api/generate"
    
    full_prompt = f"Context: {context}\n\nTask: {prompt}"
    
    payload = {
        "model": "llama3",
        "prompt": full_prompt,
        "stream": False
    }
    
    try:
        response = requests.post(url, json=payload)
        return response.json().get("response", "")
    except Exception as e:
        return f"Error communicating with Ollama: {str(e)}"

if __name__ == "__main__":
    print(f"Connected to Base: {w3.is_connected()}")
    block = get_latest_block()
    print(f"Latest block on Base: {block}")
    
    # Example RAG pipeline execution
    context = f"The current block on Base network is {block}. Gas fees are low."
    prompt = "Analyze the current network state and determine if an ERC-4626 vault rebalance is optimal."
    
    print("\nQuerying AI Agent...")
    decision = query_ollama(prompt, context)
    print(f"AI Decision:\n{decision}")
