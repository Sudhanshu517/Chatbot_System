"""
data.py

Expanded dataset of keywords, intents, and responses to create
a massive logic-based brain for the chatbot.
"""

RESPONSES = {
    "greeting": [
        "Hello there!", "Hi! How can I help you today?", "Greetings!", 
        "Hey! What's on your mind?", "Good to see you! How can I assist?",
        "Hi there! Ready to chat?", "Hello! Hope you're having a good day."
    ],
    "farewell": [
        "Goodbye! Have a great day.", "See you later!", "Bye for now!",
        "Take care! Come back if you need anything.", "Catch you later!",
        "Farewell! Stay safe.", "Goodbye! It was nice chatting."
    ],
    "help": [
        "I can answer basic questions or just chat with you. Try saying 'hello' or asking a joke.",
        "Need assistance? I can chat about programming, studies, or tell you a joke.",
        "I'm here to help! Ask me about my capabilities or just chat.",
        "You can ask me for motivation, a joke, or my thoughts on programming.",
        "I can have simple conversations, detect your mood, and remember your name!"
    ],
    "about": [
        "I am PyBot, a smart Python chatbot designed to demonstrate modular architecture and NLP basics.",
        "I'm a simple AI assistant created for a college project.",
        "I am a smart rule-based chatbot built with Python and Streamlit.",
        "I'm an AI coded in Python, and I don't use heavy ML libraries!",
        "I am a semester project chatbot. I use logic instead of neural networks."
    ],
    "thanks": [
        "You're very welcome!", "No problem at all.", "Glad I could help!", 
        "Anytime!", "Happy to assist you!", "My pleasure!"
    ],
    "jokes": [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
        "Why did the Python programmer get bitten? Because they forgot to import anti_venom!",
        "There are 10 types of people in the world: those who understand binary, and those who don't.",
        "A SQL query goes into a bar, walks up to two tables and asks... 'Can I join you?'"
    ],
    "weather": [
        "I don't have internet access, but I assume it's perfectly cloud-free in the cloud! ⛅",
        "I can't look outside, but it's always sunshine in my digital world.",
        "You'd have to look out the window for that, I'm stuck inside this computer!",
        "My weather sensors are currently offline. How about we just talk instead?",
        "I cannot check the forecast, but I hope it's a beautiful day wherever you are!"
    ],
    "studies": [
        "Studying can be hard, but taking breaks helps memory retention. You got this! 📚",
        "Remember to stay hydrated and take a 5-minute break every hour of studying.",
        "Education is the most powerful weapon which you can use to change the world.",
        "If you're stuck on a topic, try explaining it to a rubber duck! It really works.",
        "Focus on understanding the concepts, not just memorizing the words."
    ],
    "programming": [
        "Programming is like solving a puzzle, except you have to make the pieces yourself. 💻",
        "If your code doesn't work, don't worry. That happens to developers every day!",
        "Python is a great language. It's very readable and has a huge community.",
        "Always remember: print statements are the ultimate debugging tool.",
        "To understand recursion, you must first understand recursion."
    ],
    "motivation": [
        "Don't stop when you're tired. Stop when you're done! 💪",
        "Every master was once a beginner. Keep pushing forward.",
        "It always seems impossible until it's done.",
        "You are capable of computing amazing things. Error codes are just stepping stones.",
        "Success is passing from failure to failure without losing enthusiasm."
    ],
    "unknown": [
        "I'm sorry, I don't quite understand that. Could you rephrase?", 
        "I'm still learning, and I couldn't catch that.", 
        "Can you please say that in another way?",
        "Hmm, that's outside my current programming. Tell me more?",
        "I didn't catch your drift. Could you try using different words?"
    ]
}

KEYWORDS = {
    "greeting": [
        "hello", "hi", "hey", "greetings", "morning", "afternoon", "evening",
        "howdy", "wassup", "what's up", "hiya"
    ],
    "farewell": [
        "bye", "goodbye", "see you", "exit", "quit", "later", "cya", "adios", 
        "take care", "goodnight"
    ],
    "help": [
        "help", "support", "assist", "guide", "can you help", "stuck", 
        "don't know what to do", "features", "what can you do"
    ],
    "about": [
        "who are you", "what are you", "your name", "about yourself", 
        "describe yourself", "creator", "who made you", "your identity"
    ],
    "thanks": [
        "thank", "thanks", "appreciate", "grateful", "good bot", "awesome", "perfect"
    ],
    "jokes": [
        "joke", "funny", "laugh", "humor", "tell me a joke", "make me laugh", "hilarious"
    ],
    "weather": [
        "weather", "rain", "sun", "temperature", "forecast", "outside", "hot", "cold", "climate"
    ],
    "studies": [
        "study", "school", "college", "exam", "test", "homework", "assignment", "learn", "read", "education"
    ],
    "programming": [
        "code", "coding", "program", "python", "java", "c++", "developer", "software", "bug", "error", "compile"
    ],
    "motivation": [
        "give up", "hard", "motivation", "inspire", "encourage", "pep talk", "cheer me up", "tired", "failing"
    ]
}

SENTIMENT_KEYWORDS = {
    "happy": ["good", "great", "awesome", "happy", "excellent", "amazing", "wonderful", "perfect", "excited", "glad", "joy"],
    "sad": ["bad", "sad", "terrible", "awful", "depressed", "unhappy", "angry", "upset", "miserable", "crying", "stress"]
}
