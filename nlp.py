"""
nlp.py

Text preprocessing and advanced Keyword-Scoring system.
Provides robust text understanding without needing Machine Learning libraries.
"""
import string
from data import KEYWORDS, SENTIMENT_KEYWORDS

def preprocess_text(text: str) -> str:
    """
    Cleans incoming text by converting to lowercase, stripping edges, 
    and removing all punctuation.
    """
    text = text.lower().strip()
    # Replace punctuation with empty strings
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def extract_name(text: str) -> str:
    """
    Extracts a user's name utilizing variation templates.
    """
    cleaned = preprocess_text(text)
    
    templates = ["my name is ", "i am ", "im ", "call me "]
    for template in templates:
        if template in cleaned:
            parts = cleaned.split(template)
            # Ensure there is text after the template
            if len(parts) > 1 and parts[1].strip():
                # Extract just the first word after the template and capitalize it
                return parts[1].strip().split()[0].title()
    return None

def detect_intent_scored(text: str) -> str:
    """
    Scoring-based Intent Detection System.
    Instead of finding the first match, we score all categories based on
    how many overlapping keywords exist, finding the best 'fit'.
    """
    cleaned_text = preprocess_text(text)
    words = cleaned_text.split()
    
    scores = {intent: 0 for intent in KEYWORDS}
    
    for intent, keywords_list in KEYWORDS.items():
        for keyword in keywords_list:
            if " " in keyword:
                # Handle multi-word keyphrases (e.g. "tell me a joke")
                if keyword in cleaned_text:
                    scores[intent] += 2  # Higher weight for full phrases
            else:
                # Handle single word checks
                if keyword in words:
                    scores[intent] += 1
                    
    # Determine the category with the highest score
    best_intent = "unknown"
    highest_score = 0
    
    for intent, score in scores.items():
        if score > highest_score:
            highest_score = score
            best_intent = intent
            
    return best_intent

def detect_sentiment_scored(text: str) -> str:
    """
    Evaluates both positive and negative keywords.
    Returns the net sentiment.
    """
    cleaned_text = preprocess_text(text)
    words = cleaned_text.split()
    
    happy_score = 0
    sad_score = 0
    
    for word in SENTIMENT_KEYWORDS["happy"]:
        if word in words:
            happy_score += 1
            
    for word in SENTIMENT_KEYWORDS["sad"]:
        if word in words:
            sad_score += 1
            
    if happy_score > sad_score:
        return "positive"
    elif sad_score > happy_score:
        return "negative"
        
    return "neutral"
