# PolicyMind – Company Policy RAG Assistant

This project is a small Retrieval Augmented Generation (RAG) based assistant designed to answer questions from company policy documents such as refund, shipping, and cancellation policies.

This project was completed as part of an AI Engineer take-home assignment focused on prompt engineering, grounded responses, and evaluation of LLM outputs.

---

## Overview

The goal of this project was not to build a fancy UI, but to focus on improving the reliability of LLM responses when working with structured company documents.

The assistant retrieves relevant policy sections and generates answers strictly grounded in the retrieved context.  
If the information is missing, the system responds safely instead of guessing.

---

## Why I Built This

While experimenting with LLMs, I noticed that models often sound confident even when they are incorrect.  
For this assignment, I wanted to design a system that:

- Answers only from available documents  
- Clearly indicates when information is not present  
- Produces structured and easy-to-read responses  
- Minimizes hallucinations  

The idea was to simulate how a real internal company policy assistant should behave.

---

## How It Works (High Level Architecture)

The pipeline is intentionally simple and readable:

1. Policy documents are loaded  
2. Text is cleaned and split into chunks  
3. Embeddings are generated locally  
4. Chunks are stored in a vector database  
5. Relevant chunks are retrieved based on the question  
6. The LLM generates an answer using only that context  

A top-k retrieval strategy is used to balance relevance and context coverage.

---

## Tech Stack

- Python  
- LangChain  
- ChromaDB (Vector Database)  
- Ollama (Local LLM – Llama3 / Phi3)  
- Local embedding model (nomic-embed-text)

Local models were intentionally used to keep the system cost-efficient and reproducible.

---

## Data Preparation Strategy

Policy documents were chunked using:

- **Chunk size:** ~700  
- **Overlap:** ~120  

Policy text is usually written in structured clauses, so slightly larger chunks helped preserve semantic meaning.  
Overlap was added to avoid losing information near chunk boundaries.

---

## RAG Pipeline Design

The system follows a standard RAG flow:

Documents → Chunking → Embeddings → Vector Store → Retrieval → Prompt → LLM → Structured Answer

Key decisions:

- Similarity-based retrieval  
- Top-k = 3  
- Context passed directly to LLM  
- Grounded response generation

---

## Prompt Engineering

### Initial Prompt

The initial version simply asked the model to answer from the provided context.  
This sometimes resulted in generic or slightly speculative answers.

### Improved Prompt

The improved version added:

- Clear role definition (policy assistant)  
- Strict instruction to avoid outside knowledge  
- Fallback response when information is missing  
- Structured output format  
- Confidence indicator  

After iteration, the responses became more grounded and consistent.

---

## Evaluation Approach

A small evaluation set was created with mixed question types:

- Fully answerable  
- Partially answerable  
- Not present in documents  

Each response was manually evaluated on:

- Accuracy  
- Hallucination avoidance  
- Clarity  

A simple rubric was used:

- ✅ Correct  
- ⚠️ Partial  
- ❌ Incorrect  

---

## Edge Case Handling

The system explicitly handles:

1. No relevant chunks retrieved  
2. Question outside the knowledge base  

In both cases, the assistant returns a safe fallback instead of generating uncertain information.

---

## Trade-offs

Since this was a short take-home project:

- Dataset size is small  
- No reranking step implemented  
- No hybrid search (BM25 + vector)  
- Evaluation is manual  

The focus was on reasoning, prompt design, and grounding rather than optimization.

---

## Future Improvements

If extended further, I would:

- Add a reranking layer  
- Implement hybrid retrieval  
- Introduce automated evaluation (LLM-as-judge)  
- Add logging and tracing for failure analysis  
- Add conversation memory

---

## What I’m Most Proud Of

The prompt iteration process.  
Small changes in instruction design noticeably reduced hallucinations and improved the structure of the responses.

---

## What I Would Improve Next

I would add a reranking stage and an automated evaluation pipeline to better measure retrieval quality and answer correctness.

---

## Project Structure
policy_rag/
│
├── data/              # Policy documents
├── src/               # RAG pipeline modules
├── eval/              # Evaluation dataset and notes
├── main.py            # CLI interface
├── requirements.txt
└── README.md

---

## How to Run Locally

Install dependencies:

pip install -r requirements.txt

Start Ollama:
Pull required models:
Run the assistant:
Then ask questions directly in the terminal.