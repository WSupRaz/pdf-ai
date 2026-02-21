import requests
from PyPDF2 import PdfReader
import os
from dotenv import load_dotenv

# load env
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    print("API key not found")
    exit()

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# READ PDF
reader = PdfReader("sample.pdf")

text = ""

for page in reader.pages:
    text += page.extract_text()

print("PDF Loaded Successfully\n")

# ASK QUESTION
question = input("Ask something about PDF: ")

# SEND TO AI
data = {
    "model": "openai/gpt-3.5-turbo",
    "messages": [
        {"role": "system", "content": "Answer ONLY from the PDF content"},
        {"role": "user", "content": f"PDF:\n{text}\n\nQuestion: {question}"}
    ]
}

response = requests.post(url, headers=headers, json=data)
result = response.json()

answer = result["choices"][0]["message"]["content"]

print("\nAI Answer:\n", answer)