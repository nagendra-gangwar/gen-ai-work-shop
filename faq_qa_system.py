#!/usr/bin/env python3
"""
FAQ-based Q&A System using Google Gemini

This script allows users to ask questions and get answers based on FAQ documents
stored in a directory.

Requirements:
    pip install google-generativeai

Setup:
    1. Get API key from: https://aistudio.google.com/
    2. Set environment variable: export GEMINI_API_KEY="your-api-key"
    3. Create a directory with FAQ files (e.g., faqs/)
    4. Run this script: python faq_qa_system.py
"""

import os
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False


def load_faqs_from_directory(faq_dir):
    """Load all FAQ files from a directory."""
    faq_dir = Path(faq_dir)
    
    if not faq_dir.exists():
        print(f"Error: FAQ directory '{faq_dir}' does not exist!")
        return None
    
    faq_files = []
    supported_extensions = ['*.txt', '*.md', '*.rst']
    
    for ext in supported_extensions:
        faq_files.extend(faq_dir.glob(ext))
    
    faq_files = list(set(faq_files))
    
    if not faq_files:
        print(f"Warning: No FAQ files found in '{faq_dir}'")
        print(f"Supported formats: .txt, .md, .rst")
        return None
    
    print(f"Found {len(faq_files)} FAQ file(s):")
    for faq_file in faq_files:
        print(f"  - {faq_file.name}")
    
    all_faqs = []
    for faq_file in faq_files:
        try:
            with open(faq_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if content:
                    all_faqs.append({
                        'filename': faq_file.name,
                        'content': content
                    })
        except Exception as e:
            print(f"Warning: Could not read {faq_file}: {e}")
    
    if not all_faqs:
        print("Error: No valid FAQ content found!")
        return None
    
    return all_faqs


def create_faq_context(faqs):
    """Create a formatted context string from FAQ files."""
    context_parts = []
    
    for faq in faqs:
        context_parts.append(f"=== FAQ File: {faq['filename']} ===\n{faq['content']}\n")
    
    return "\n".join(context_parts)


def initialize_model():
    """Initialize the Gemini model."""
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    
    try:
        models = genai.list_models()
        available = [m.name for m in models if 'generateContent' in m.supported_generation_methods]
        
        if not available:
            raise Exception("No models with generateContent support found")
        
        preferred_patterns = [
            "gemini-2.5-flash",
            "gemini-1.5-flash",
            "gemini-1.5-pro",
            "gemini-pro"
        ]
        
        selected_model = None
        for pattern in preferred_patterns:
            matching = [m for m in available if pattern in m]
            if matching:
                selected_model = matching[0]
                break
        
        if not selected_model:
            selected_model = available[0]
        
        print(f"Using model: {selected_model}\n")
        return genai.GenerativeModel(selected_model)
        
    except Exception as e:
        print(f"Error initializing model: {e}")
        raise


def answer_question(model, faq_context, question):
    """Answer a question based on FAQ context."""
    prompt = f"""You are a helpful assistant that answers questions based on the following FAQ documents.

FAQ Documents:
{faq_context}

Instructions:
- Answer the user's question using ONLY the information provided in the FAQ documents above
- If the answer is not found in the FAQs, say "I couldn't find an answer to this question in the FAQ documents. Please contact support for more information."
- Be concise and clear
- If relevant, mention which FAQ file contains the answer

User Question: {question}

Answer:"""

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error generating answer: {e}"


def main():
    """Main function to run the FAQ Q&A system."""
    print("=" * 70)
    print("FAQ-based Q&A System")
    print("=" * 70)
    print()
    
    if not GEMINI_AVAILABLE:
        print("ERROR: google-generativeai package not found!")
        print("\nPlease install it:")
        print("  pip install google-generativeai")
        sys.exit(1)
    
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    if not gemini_api_key:
        print("ERROR: GEMINI_API_KEY environment variable not set!")
        print("\nPlease set your API key:")
        print("  1. Get API key from: https://aistudio.google.com/")
        print("  2. Set: export GEMINI_API_KEY='your-api-key'")
        print("  3. Run script again")
        sys.exit(1)
    
    faq_dir = os.getenv("FAQ_DIR", "faqs")
    print(f"Loading FAQs from directory: {faq_dir}\n")
    
    faqs = load_faqs_from_directory(faq_dir)
    if not faqs:
        print(f"\nPlease create FAQ files in the '{faq_dir}' directory.")
        print("Supported formats: .txt, .md, .rst")
        sys.exit(1)
    
    print(f"\n✓ Loaded {len(faqs)} FAQ file(s)\n")
    
    try:
        model = initialize_model()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    faq_context = create_faq_context(faqs)
    
    print("=" * 70)
    print("Ready to answer questions! (Type 'quit' or 'exit' to stop)")
    print("=" * 70)
    print()
    
    while True:
        try:
            question = input("Your question: ").strip()
            
            if question.lower() in ['quit', 'exit', 'q']:
                print("\nGoodbye!")
                break
            
            if not question:
                print("Please enter a question.\n")
                continue
            
            print("\nSearching FAQs...")
            answer = answer_question(model, faq_context, question)
            print(f"\nAnswer:\n{answer}\n")
            print("-" * 70)
            print()
            
        except EOFError:
            print("\n\nInput stream closed. Exiting...")
            break
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")
            break


if __name__ == "__main__":
    main()
