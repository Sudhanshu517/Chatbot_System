# 🤖 Smart AI Chatbot System

A sophisticated, rule-based chatbot application built entirely in Python without relying on external Machine Learning libraries or APIs. This project utilizes a custom Natural Language Processing (NLP) scoring mechanism to demonstrate advanced state management, sentiment tracking, and modular architecture.

## ✨ Features
*   **Modern Dashboard:** Built using Streamlit for a responsive, chat-like user interface.
*   **Advanced NLP Scoring Algorithm:** Matches user intents dynamically using weighted scoring, rather than simple dictionary searching.
*   **Sentiment Analysis:** Reads emotional context (positive vs. negative) and adjusts the chatbot's dynamic fallback responses accordingly.
*   **Context Memory:** Saves basic conversation states (like the user's name) across the session.
*   **Modular Architecture:** Cleanly isolates presentation (`main.py`), business logic (`nlp.py`), state variables (`chatbot.py`), and data blocks (`data.py`).

## 📁 Project Structure
```text
PROJECT/
├── main.py        # Streamlit App & User Interface
├── chatbot.py     # Main Chatbot State & Response Pipeline
├── nlp.py         # Custom Text Preprocessing & NLP Intent Scoring
├── data.py        # Massive Dictionary mapping Intents and Responses
├── utils.py       # Helper functions (Time Formatting)
└── .gitignore     # Git ignores
```

## 🚀 How to Run

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Install Dependencies
This project relies ONLY on standard Python libraries and Streamlit.
```bash
pip install streamlit
```

### 3. Start the Application
Navigate to the root directory of the project in your terminal and execute:
```bash
streamlit run main.py
```
This will automatically spin up a local development server and open the web dashboard in your default browser.

## 🧠 How the AI Works (No ML)
When a message is received:
1.  **Normalization:** The NLP engine strips all punctuation and normalizes string casing.
2.  **Context Checking:** Scans for patterns like "My name is..." to update local class variables.
3.  **Intent & Sentiment Scoring:** Loops through hundreds of keywords simultaneously to mathematically score which behavioral intent the user aligns with.
4.  **Response Formulation:** Cross-references the winning Category Intent with the calculated Sentiment Flag to generate a dynamic fallback or predefined response block.
