
# Carbyn AI API Documentation

Base URL:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

---

# 1. Health API

## GET /health

Checks whether backend services are running.

### Response

```json
{
  "status": "healthy",
  "service": "Carbyn AI Backend"
}
````

---

# 2. Assistant Query API

## POST /assistant/query

Handles text-only and voice-only troubleshooting queries using Retrieval-Augmented Generation (RAG).

### Request Body

```json
{
  "query": "Why does a circuit breaker trip repeatedly?"
}
```

### Response

```json
{
  "response": "Detailed troubleshooting guidance with citations..."
}
```

### Features

* Technical manual retrieval
* Context-aware troubleshooting
* Source citations
* Safety recommendations

---

# 3. Speech Transcription API

## POST /speech/transcribe

Converts voice input into text using OpenAI Whisper.

### Form Data

| Parameter | Type       |
| --------- | ---------- |
| file      | Audio File |

### Supported Audio Formats

* mp3
* wav
* m4a

### Example Response

```json
{
  "filename": "audio.wav",
  "transcription": "This breaker keeps overheating."
}
```

### Features

* Speech-to-text conversion
* Hands-free interaction
* Voice diagnostics support

---

# 4. Vision Analysis API

## POST /vision/analyze-image

Analyzes uploaded equipment images using Gemini Vision.

### Form Data

| Parameter | Type   |
| --------- | ------ |
| file      | Image  |
| query     | String |

### Supported Image Formats

* png
* jpg
* jpeg

### Example Request

Query:

What issue do you observe in this panel?

### Example Response

```json
{
  "filename": "panel.jpg",
  "analysis": "Detected overheating and loose wiring."
}
```

### Features

* Equipment understanding
* Visual diagnostics
* Fault identification
* Safety hazard detection

---

# 5. Multimodal Equipment Analysis API

## POST /multimodal/analyze-equipment

Handles image + text and image + voice workflows.

### Form Data

| Parameter | Type   |
| --------- | ------ |
| file      | Image  |
| query     | String |

### Example Query

Why is this breaker overheating?

### Example Response

```json
{
  "filename": "breaker.jpg",
  "analysis": "Step-by-step troubleshooting guidance..."
}
```

### Features

* Image understanding
* Voice-assisted diagnostics
* RAG-based retrieval
* Grounded responses with citations
* Step-by-step repair guidance

---

# Retrieval-Augmented Generation (RAG)

The system uses:

* Technical Manuals
* SOP Documents
* Equipment Guides
* Troubleshooting PDFs

### Pipeline

1. Documents are chunked
2. Embeddings generated
3. Stored in ChromaDB
4. Relevant chunks retrieved
5. Gemini generates grounded response

---

# AI Stack

| Component      | Technology           |
| -------------- | -------------------- |
| Frontend       | Streamlit            |
| Backend        | FastAPI              |
| Speech-to-Text | OpenAI Whisper       |
| Vision AI      | Google Gemini Vision |
| LLM            | Google Gemini        |
| Retrieval      | LangChain            |
| Vector DB      | ChromaDB             |

---

# Error Handling

The APIs support:

* Invalid file validation
* Audio/image format checks
* Temporary file cleanup
* HTTP exception handling
* Graceful backend failures

### Example Error

```json
{
  "detail": "Invalid image format"
}
```

---

# Supported Workflows

## Text Only

User asks troubleshooting query using text.

## Voice Only

User speaks query → Whisper transcribes → RAG response generated.

## Image + Text

User uploads equipment image and asks question.

## Image + Voice

User uploads image and records voice query for multimodal troubleshooting.

---

# Future Improvements

* Real-time camera feed
* Streaming responses
* Text-to-Speech output
* Edge deployment optimization
* Wearable device integration
* Advanced agent workflows

```

