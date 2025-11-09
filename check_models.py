#!/usr/bin/env python3
"""
Check available Google Gemini models
"""
import os
from dotenv import load_dotenv

load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")

if not google_api_key or google_api_key == "your_google_api_key_here":
    print("❌ GOOGLE_API_KEY not configured in .env")
    exit(1)

try:
    import google.generativeai as genai
    
    genai.configure(api_key=google_api_key)
    
    print("\n" + "="*80)
    print("  AVAILABLE GOOGLE GEMINI MODELS")
    print("="*80 + "\n")
    
    models = genai.list_models()
    
    print("Available models:")
    for model in models:
        print(f"\n📦 Model: {model.name}")
        print(f"   Display Name: {model.display_name}")
        print(f"   Description: {model.description}")
        print(f"   Version: {model.version}")
        print(f"   Supported Methods: {model.supported_generation_methods}")
        
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTrying alternative approach with langchain...")
    
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        # Try to initialize and get model info
        test_models = [
            "gemini-pro",
            "gemini-1.5-pro",
            "gemini-1.5-flash",
            "gemini-2.0-pro",
            "gemini-1.0-pro",
        ]
        
        print("\n" + "="*80)
        print("  TESTING MODEL AVAILABILITY")
        print("="*80 + "\n")
        
        for model_name in test_models:
            try:
                print(f"Testing {model_name}...", end=" ")
                llm = ChatGoogleGenerativeAI(
                    model=model_name,
                    google_api_key=google_api_key,
                    convert_system_message_to_human=True
                )
                print("✅ Available")
            except Exception as e:
                print(f"❌ Not available: {str(e)[:60]}...")
                
    except Exception as e2:
        print(f"❌ Alternative approach failed: {e2}")
