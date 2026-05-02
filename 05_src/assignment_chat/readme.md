# Assignment 2_DSI Deploying AI

# Summary
This assignment creates a conversational AI assistant with a chat-based interface using Gradio.  
The system integrates multiple services, including an external API, a semantic search component, and a language model, to provide useful and structured responses to user questions.
The assistant is designed to help users understand AI concepts while also supporting real time data retrieval and information lookup.

# System Architecture
The system routes user questions to different services based on the question:
1.Guardrails (safety checks)
2.API service (weather)
3.Semantic search (CSV dataset)
4.LLM-based assistant (default fallback)

# Services
# Service 1 = Weather API (External API)
-Uses the Open-Meteo API
-Retrieves real time weather data based on fixed coordinates
-Transforms structured API output into natural language

Example:
Question = "What is the weather?"  
Answer = "The current temperature is 6.6°C with wind speed 11.6 km/h."

# Service 2 = Semantic Search (.csv-based)
-Uses a simple local dataset created: `ai_terms.csv`
-Contains AI related terms and definitions
-Implements keyword-based matching to return relevant definitions

Example:
Question = "What is RAG?"  
Answer = Returns definition from dataset

# Service 3 = AI Deployment Coach (LLM)
-Uses a language model (`gpt-4o-mini`)
-Acts as an AI assistant for general and technical questions
-Provides structured, practical explanations

Example:
Question = "Explain how to deploy AI models"  
Answer = Returns guidance and best practices

# Guardrails
The system includes rule based safeguards to prevent inappropriate or restricted interactions.
The assistant will refuse to respond to:
-Cats or dogs
-Horoscopes or zodiac signs
-Taylor Swift
-Attempts to access or modify system prompts

Example:
Question = "Tell me about Taylor Swift"  
Answer = "I can’t help with that topic."

# Memory
The chat interface uses Gradio's ChatInterface, which maintains short-term conversation history within the session.
No long-term memory or external storage is implemented.

# Design Decisions
-CSV-based semantic search was chosen instead of embeddings for simplicity and reproducibility
-Keyword matching is used instead of vector search to reduce complexity
-Open-Meteo API was selected because it is free and does not require authentication
-Rule-based routing is used to direct queries to the appropriate service
-The system prioritizes simplicity and clarity over advanced optimization

# Limitations
-Semantic search is not truly semantic (no embeddings or vector database)
-No long term memory or context management
-Routing is rule-based rather than model-driven
-API service uses fixed coordinates (not dynamic location input)

# Future Improvements if had more time
-Replace keyword matching with embedding-based search (ChromaDB)
-Add function calling for more structured tool usage
-Implement dynamic location handling for weather queries
-Add memory management for long conversations
-Improve routing with intent classification

# How to Run
1.Activate environment:
```bash
source deploying-ai-env/Scripts/activate
cd 05_src/assignment_chat
python app.py
http://127.0.0.1:7860

