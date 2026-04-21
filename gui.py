"""
gui.py

Tkinter based graphical user interface for the Smart Chatbot.
Demonstrates GUI programming in Python.
"""
import tkinter as tk
from tkinter import scrolledtext, messagebox
from chatbot import SmartChatbot
from utils import format_message

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Chatbot System")
        self.root.geometry("500x600")
        self.root.configure(bg="#f0f0f0")
        
        # Initialize the chatbot engine
        self.bot = SmartChatbot("AI-Bot")
        
        self.setup_ui()
        self.load_initial_history()

    def setup_ui(self):
        """
        Sets up the Tkinter widgets for the application using object-oriented concepts.
        """
        # Top Frame for Chat History
        chat_frame = tk.Frame(self.root, bg="#e0e0e0")
        chat_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # ScrolledText widget for displaying conversation
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame, wrap=tk.WORD, font=("Consolas", 10), state='disabled', bg="#ffffff", fg="#333333"
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)

        # Bottom Frame for User Input and Buttons
        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(padx=10, pady=(0, 10), fill=tk.X)

        self.user_input = tk.Entry(input_frame, font=("Arial", 12))
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        # Bind the enter key to send message
        self.user_input.bind('<Return>', lambda event: self.send_message())

        # Send Button
        send_btn = tk.Button(
            input_frame, text="Send", font=("Arial", 10, "bold"), 
            bg="#4caf50", fg="white", command=self.send_message
        )
        send_btn.pack(side=tk.LEFT, padx=(0, 5))

        # Clear Chat Button
        clear_btn = tk.Button(
            input_frame, text="Clear Chat", font=("Arial", 10, "bold"), 
            bg="#f44336", fg="white", command=self.clear_chat
        )
        clear_btn.pack(side=tk.LEFT)

    def display_message(self, text):
        """
        Formats and inserts a text message into the chat display.
        """
        self.chat_display.configure(state='normal')
        self.chat_display.insert(tk.END, text + "\n\n")
        self.chat_display.configure(state='disabled')
        # Scroll to bottom
        self.chat_display.yview(tk.END)

    def load_initial_history(self):
        """
        Loads history from the JSON array and displays it sequentially.
        Demonstrates loops over lists and dictionaries.
        """
        if self.bot.history:
            self.display_message("--- Loaded Previous Chat History ---")
            for msg in self.bot.history:
                # Slice timestamp to get HH:MM instead of YYYY-MM-DD HH:MM:SS
                time_only = msg['timestamp'][11:16] if len(msg['timestamp']) >= 16 else msg['timestamp']
                formatted = f"[{time_only}] {msg['sender']}: {msg['text']}"
                self.display_message(formatted)
        else:
            self.display_message("--- Start of a New Conversation ---")

    def send_message(self):
        """
        Event handler for the Send button and Enter key.
        """
        user_text = self.user_input.get()
        # Exception/Error handling if user inputs empty string
        if not user_text.strip():
            messagebox.showwarning("Empty Input", "Please enter a message.")
            return

        # Clear the input box
        self.user_input.delete(0, tk.END)

        # Display User Message
        user_formatted = format_message("You", user_text)
        self.display_message(user_formatted)

        # Get and display Bot Response
        bot_response = self.bot.get_response(user_text)
        bot_formatted = format_message(self.bot.name, bot_response)
        self.display_message(bot_formatted)

    def clear_chat(self):
        """
        Clears the chat window and the saved history.
        """
        if messagebox.askyesno("Confirm Clear", "Are you sure you want to clear chat history?"):
            self.bot.clear_history()
            
            self.chat_display.configure(state='normal')
            self.chat_display.delete('1.0', tk.END)
            self.chat_display.configure(state='disabled')
            
            self.display_message("--- Chat Cleared ---")
