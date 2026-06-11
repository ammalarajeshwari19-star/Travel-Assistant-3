# Intelligent Travel Assistant

## Features

* Gemini API Integration
* LangGraph Workflow
* FastAPI Backend
* Streaming Responses
* Retry Logic with Exponential Backoff
* Weather Tool (OpenWeather API)
* Attractions Tool (Gemini AI)
* Flight Search Tool

## Run Project

Activate virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run application:

```bash
uvicorn app:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

Endpoint:

POST /travel-assistant
