# AI Chatbot for Student Services

A simple Generative AI chatbot that helps students get answers to common student-service questions.

## Project Overview

This chatbot allows students to ask questions about services such as:

- Fees
- Hostel
- Library
- Other student services

The chatbot searches the available student-service information and uses the Groq AI model to generate a simple answer.

If the required information is not available, the chatbot tells the user that it does not have that information.

## How It Works

The project uses a RAG (Retrieval-Augmented Generation) approach.

```text
Student asks a question
        ↓
Question is converted into an embedding
        ↓
Relevant information is retrieved
        ↓
Information is sent to Groq
        ↓
Groq generates the answer
        ↓
Answer is shown in the chatbot
