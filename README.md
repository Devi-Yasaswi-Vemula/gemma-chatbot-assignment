# Gemma Chatbot – Minimal Working Prototype

## Objective
Build a simple chatbot that:
1. Takes user input
2. Passes the query to Gemma
3. Returns generated response

## Approach
I used Ollama to host the Gemma 2B model(gemma:2b) locally and Streamlit to build a lightweight chatbot interface.

## Workflow
User Query → Streamlit UI → Ollama Local API → Gemma Model → Response

## Technologies Used
- Python
- Streamlit
- Ollama
- Gemma 2B
- Requests

## Setup Steps
1. Install Ollama
   ```bash
    irm https://ollama.com/install.ps1 | iex
    ```
2. Pull Gemma model:
   ```bash
   ollama pull gemma:2b
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
    ```
4. Run:
   ```bash
   streamlit run app.py
   ```
5. Open in any browser
    "http://localhost:8501"