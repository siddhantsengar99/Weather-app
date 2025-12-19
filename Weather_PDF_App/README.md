# Weather and PDF Query App

A simple Streamlit app that can answer questions about weather and extract information from a PDF about Climate Change.

Note: Streamlit takes time to load so wait patiently

## Features

- **Weather Queries**: Get current weather for any city
- **PDF Q&A**: Ask questions about Climate Change from the PDF document

## Setup Instructions

### 1. Install Python Packages

```bash
pip install -r requirements.txt
```
### 2. Run the App

```bash
streamlit run app.py
```

The app will open in your browser at http://localhost:8502

## Usage Examples

### Weather Queries
- "weather in London"
- "weather in New York"
- "weather Paris"

### PDF Queries
- "What is climate change?"
- "What are the effects of climate change?"
- "Tell me about global warming"

## File Structure

```
 app.py              # Streamlit UI
 graph.py            # Query logic
 main.py             # Weather functionality
 rag.py              # PDF Q&A functionality
 llm.py              # OpenAI helper functions
 data/  ---- file PDF
   
 requirements.txt
 .env                # API keys 
```
