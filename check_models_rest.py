#!/usr/bin/env python3
"""
Check available Google Gemini models using REST API
"""
import os
import json
import urllib.request
from dotenv import load_dotenv

load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")

if not google_api_key or google_api_key == "your_google_api_key_here":
    print("❌ GOOGLE_API_KEY not configured in .env")
    exit(1)

print("\n" + "="*80)
print("  QUERYING AVAILABLE GOOGLE GEMINI MODELS")
print("="*80 + "\n")

try:
    # Use the Google API to list models
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={google_api_key}"
    
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())
    
    print("Available models:\n")
    
    if "models" in data:
        for model in data["models"]:
            name = model.get("name", "Unknown")
            display_name = model.get("displayName", "N/A")
            description = model.get("description", "N/A")
            
            # Extract model ID from name (e.g., "models/gemini-pro" -> "gemini-pro")
            model_id = name.split("/")[-1] if "/" in name else name
            
            print(f"📦 {model_id}")
            print(f"   Display Name: {display_name}")
            if len(description) < 100:
                print(f"   Description: {description}")
            print()
    
    print("="*80)
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Check if GOOGLE_API_KEY is valid")
    print("2. Check if the API has been enabled in Google Cloud Console")
    print("3. Try using a simpler model name like 'gemini-pro-vision'")
