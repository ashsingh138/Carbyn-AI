# Carbyn AI - Industrial Troubleshooting Assistant

AI-Powered Real-Time Assistant for Hands-Free Industrial Workers

---

# Overview

Carbyn AI is a multimodal industrial troubleshooting assistant designed for maintenance technicians and field workers.

The system combines:

- Voice AI (Speech-to-Text)
- Computer Vision
- Retrieval-Augmented Generation (RAG)
- Technical Manual Retrieval
- Step-by-Step Diagnostic Guidance

The assistant enables technicians to:
- Upload equipment images
- Speak diagnostic queries
- Ask technical questions
- Receive grounded troubleshooting guidance with citations

---

# Features

## Multimodal Inputs

- Text Input
- Voice Input (Whisper STT)
- Image Upload
- Combined Voice + Image Queries

---

## AI Capabilities

- Equipment understanding using Gemini Vision
- RAG-based retrieval from technical manuals
- Step-by-step troubleshooting guidance
- Safety warnings and repair procedures
- Source citations from manuals

---

## Supported Equipment

- Circuit Breakers
- Electrical Panels
- Industrial Control Systems
- HVAC Components

---

# System Architecture

## Frontend

- Streamlit

## Backend

- FastAPI

## AI Services

- Google Gemini Vision
- Google Gemini LLM
- OpenAI Whisper

## Knowledge Layer

- ChromaDB Vector Database
- LangChain Retrieval Pipeline
- PDF Manuals / SOPs

---

# Project Structure

```bash
backend/
│
├── app/
│   ├── api/
│   ├── services/
│   ├── utils/
│   ├── ingest/
│   ├── models/
│   ├── database/
│   └── data/
│
frontend/
│
├── components/
├── ui_pages/
├── assets/
└── app.py

docs/
│
├── architecture.png
├── workflow.png
└── api_docs.md
````

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your-repo-link>
cd CarbynAI
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

---

## 4. Configure Environment Variables

Create `.env` inside backend folder:

```env
GOOGLE_API_KEY=your_api_key
```

---

## 5. Install FFmpeg

Required for Whisper Speech-to-Text.

Verify installation:

```bash
ffmpeg -version
```

---

## 6. Run Backend

```bash
cd backend
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Docs:

```text
http://127.0.0.1:8000/docs
```

---

## 7. Run Frontend

```bash
cd frontend
streamlit run app.py
```

Frontend URL:

```text
http://localhost:8501
```

---
# Docker Setup

Run entire application using Docker:

```bash
docker-compose up --build
```
# Example Queries

## Text Queries

* Why does a circuit breaker trip repeatedly?
* How do I inspect an overheating panel?
* What safety precautions should I follow?

---

## Multimodal Queries

Upload breaker image and ask:

* Why is this breaker overheating?
* Identify faults in this panel.
* What should I inspect first?

---

# Workflow

1. User uploads image and/or records voice query
2. Whisper converts speech to text
3. Gemini Vision analyzes equipment image
4. RAG retrieves relevant manual context
5. Gemini LLM generates grounded response
6. Step-by-step guidance displayed with citations

---

# Technical Highlights

* Modular FastAPI backend
* Voice-enabled industrial assistant
* RAG pipeline with ChromaDB
* Vision-based equipment understanding
* Source-grounded responses with citations
* Temporary file cleanup and validation
* Real end-to-end multimodal workflow

---

# Supported Workflows

## Text Only

User enters troubleshooting query using text.

---

## Voice Only

User records voice query → Whisper transcribes → AI generates grounded response.

---

## Image + Text

User uploads equipment image and asks question.

---

## Image + Voice

User uploads image and records voice query for multimodal troubleshooting.

---

# Future Improvements

* Real-time webcam integration
* Streaming AI responses
* Text-to-Speech output
* Edge deployment optimization
* Wearable device integration
* Advanced agent workflows

---

# Demo Assets

The project includes:

* Architecture Diagram
* Workflow Diagram
* API Documentation
* Video Walkthrough

---

# AI Stack

| Component       | Technology           |
| --------------- | -------------------- |
| Frontend        | Streamlit            |
| Backend         | FastAPI              |
| Speech-to-Text  | OpenAI Whisper       |
| Vision AI       | Google Gemini Vision |
| LLM             | Google Gemini        |
| Retrieval       | LangChain            |
| Vector Database | ChromaDB             |

---

# License

This project was developed as part of the Carbyn AI Round 1 Take-Home Assignment.

```
```
