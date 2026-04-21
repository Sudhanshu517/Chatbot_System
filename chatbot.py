"""
chatbot.py

Core Chatbot Logic. Demonstrates class-based encapsulation, state tracking, 
and advanced NLP-scored response generation.
"""
import random
import nlp
from data import RESPONSES

class SmartChatbot:
    """
    Manages the bot's internal State and coordinates the Brain (NLP pipeline).
    """
    def __init__(self, name="AI-Bot"):
        self.name = name
        # State tracking
        self.context = {
            "user_name": None,
            "last_intent": None
        }

    def generate_dynamic_response(self, text: str, name: str) -> str:
        """
        Mixes predefined templates with user inputs to create feeling of intelligence.
        """
        # Dynamic echo fallback map
        if text.lower().startswith("say "):
            return f"Echoing your words: {text[4:]}"
            
        greeting = f"Hi {name}," if name else "Hmm,"
        # Returns a dynamic confirmation that the chatbot understands what was said
        return f"{greeting} I see you mentioned '{text}'. I am not fully equipped to discuss that deeply just yet, but I am learning!"

    def get_response(self, user_input: str) -> str:
        """
        Advanced Multi-Layer Response Pipeline:
        1. Handle empty input
        2. Preprocess & extract Context
        3. NLP Sentiment & Intent Scoring
        4. Response Formulating
        """
        if not user_input.strip():
            return "Please enter a valid message. 📝"

        # 1. Context Extraction (State Update)
        extracted_name = nlp.extract_name(user_input)
        if extracted_name:
            self.context["user_name"] = extracted_name
            return f"Nice to meet you, {self.context['user_name']}! I've updated my memory banks. 👋"

        # 2. Advanced NLP Analysis
        sentiment = nlp.detect_sentiment_scored(user_input)
        intent = nlp.detect_intent_scored(user_input)
        self.context["last_intent"] = intent
        
        # 3. Formulate Base Response Logic
        if intent == "unknown":
            if user_input.lower().startswith("say "):
                bot_response = self.generate_dynamic_response(user_input, self.context["user_name"])
            else:
                # Dynamic smart fallback utilizing context & sentiment
                bot_response = self.generate_dynamic_response(user_input, self.context["user_name"])
                if sentiment == "positive":
                    bot_response = "I couldn't quite catch the meaning, but your positive energy is great! " + bot_response
                elif sentiment == "negative":
                    bot_response = "I'm sorry you are feeling down. Let's try talking about something else? " + bot_response
        else:
            bot_response = random.choice(RESPONSES[intent])

            # Context-Aware modifications
            if intent == "greeting" and self.context["user_name"]:
                bot_response = f"{bot_response} Welcome back to the chat, {self.context['user_name']}! 🎉"
                
            # Response styling based on sentiment
            if sentiment == "positive" and intent not in ["greeting", "jokes", "motivation"]:
                bot_response += " 😄 Love the positive vibe!"
            elif sentiment == "negative" and intent not in ["motivation", "jokes"]:
                bot_response += " 💙 I'm here if you need a distraction."

        return bot_response
