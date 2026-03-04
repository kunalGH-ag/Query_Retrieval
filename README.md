
# AI-Based Intelligent Query Retrieval System

This project implements a **semantic search system** that retrieves relevant information from insurance policy documents using natural language queries.

Instead of keyword matching, the system uses **sentence embeddings and vector similarity search** to find the most relevant document sections.

## Features

* Semantic search using **SentenceTransformers**
* Fast vector similarity search with **FAISS**
* REST API built with **FastAPI**
* Handles natural language queries
* Efficient retrieval from large document sets

## Tech Stack

* Python
* SentenceTransformers
* FAISS
* FastAPI
* Pandas / NumPy

## How It Works

1. Documents are converted into **sentence embeddings**.
2. Embeddings are stored in a **FAISS vector index**.
3. User queries are converted to embeddings.
4. The system retrieves **most similar document sections** using vector similarity.

## Use Case

Designed for **insurance policy document search**, allowing users to quickly find relevant information by asking questions in natural language.

## Future Improvements

* Add a frontend interface
* Improve document preprocessing
* Support multiple document types
* Integrate with LLMs for answer generation

