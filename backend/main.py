import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from groq import Groq
from .retriever import search

load_dotenv()

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



client = Groq(api_key=os.getenv("GROQ_API_KEY"))


@app.get("/chat")
def chat(message: str):
    results = search(message)

    context = "\n\n".join(results)

    prompt = f"""
You are a Student Services AI assistant.

Your job is to help students with information available in the student services documents.

Use only the information provided below to answer the student's question.

Student Services information:
{context}

Student question:
{message}

If the question is about student services but the answer is not available in the information provided, say:
"I don't have that information in the student services documents."

If the question is unrelated to student services, say:
"I am designed to help with student services. Please ask me a question related to student services."

Keep your answer clear and concise.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "response": response.choices[0].message.content
    }
app.mount("/", 
          StaticFiles(directory="frontend", html=True), 
          name="frontend")