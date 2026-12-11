# Gemini AI Chatbot using LangChain

## Project Overview
A simple command-line AI chatbot developed using Python, LangChain, and Google's Gemini Generative AI API. It accepts prompts from users, sends them to the Gemini model, and displays AI-generated responses.

## Features
- Accepts user prompts through the command line.
- Generates responses using Google's Gemini AI model.
- Uses LangChain for model integration.
- Securely loads the API key from a `.env` file.
- Handles empty user inputs.
- Handles API and initialization errors.
- Supports the `exit` command to terminate the chatbot.


## Technologies Used
- Python
- LangChain
- Google Gemini API
- langchain-google-genai
- python-dotenv

## Project Structure

```text
GenAI/
│
├── main.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── venv/
```

## Installation and Setup


### 1. Create a virtual environment


python -m venv venv
```

### 3. Activate the virtual environment


.\venv\Scripts\Activate.ps1

### 4. Install dependencies

pip install -r requirements.txt


### 5. Configure the Gemini API key

Obtain an API key from Google AI Studio

Create a `.env` file in the project directory and add:

GOOGLE_API_KEY=api_key
 to run the program use:
 py main.py

## Error Handling

The chatbot handles:
- Missing API key configuration.
- Empty user prompts.
- API request failures.
