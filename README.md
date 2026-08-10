# AI Chatbot for Student Services

## Generative AI Based Student Support Chatbot

A simple Generative AI chatbot designed to help students get information about common student services such as fees, hostel and library services.

The chatbot allows students to ask questions in normal language. It searches the available student-service information and uses the Groq AI model to generate a clear and useful response.

---

## Project Overview

Students often need quick information about different college services. Instead of searching through documents or contacting different departments for basic questions, this chatbot provides a simple conversational interface.

For example, a student can ask:

> How do I pay my fees?

The system searches the student-services knowledge base, finds relevant information and sends it to the Generative AI model. The generated answer is then displayed in the chatbot.

The project is designed specifically for student services rather than general conversations.

---

## Problem Statement

Students may find it difficult to locate information about different services because the information can be spread across documents or departments.

A general AI chatbot may also provide information that is not available in the college's documents.

This project solves this problem by first retrieving relevant information from a student-services knowledge base and then using Generative AI to create the response.

---

## Objectives

- Create a chatbot for student-service questions.
- Make student-service information easier to access.
- Use Generative AI to generate natural-language answers.
- Use a custom student-services knowledge base.
- Retrieve relevant information before generating an answer.
- Handle questions for which information is not available.
- Provide a simple web-based chatbot interface.

---

## How the Chatbot Works

The chatbot follows these steps:

```text
Student asks a question
        ↓
Question is processed
        ↓
Relevant information is searched
        ↓
Useful information is retrieved
        ↓
Information + question are sent to Groq
        ↓
AI generates the answer
        ↓
Answer is displayed in the chatbot
