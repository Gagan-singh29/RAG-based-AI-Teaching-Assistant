# RAG-based-AI-Teaching-Assistant

This project implements a Retrieval-Augmented Generation (RAG) AI Teaching Assistant that answers questions based on course video lectures.
The system extracts subtitles from lectures, converts them into embeddings, and retrieves the most relevant segments to answer user questions.

---

## Features

• Video lecture transcription using Whisper  
• Chunked subtitle processing  
• Embedding generation using Ollama  
• Semantic search using cosine similarity  
• AI-generated answers with timestamps  

---

## Architecture

Video Lectures
     ↓
MP4 → MP3
     ↓
Whisper Transcription
     ↓
Chunked JSON subtitles
     ↓
Embedding Generation
     ↓
Vector Similarity Search
     ↓
LLM Answer Generation

---

## Tech Stack

Python  
Whisper  
Ollama  
NumPy  
Pandas  
Scikit-learn  

---

## Setup

Install dependencies

pip install -r requirements.txt

Start Ollama

ollama serve

Download models

ollama pull bge-m3  
ollama pull llama3.2  

---

## Usage

Create embeddings

python src/create_embeddings.py

Start AI assistant

python src/rag_assistant.py

---

# Note
Due to copyright restrictions, lecture audio and transcripts are not included in this repository.
