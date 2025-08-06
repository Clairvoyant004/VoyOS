from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import spacy
import subprocess

# Ensure the SpaCy language model is loaded
try:
    spacy.load('en_core_web_sm')
    print("SpaCy language model 'en_core_web_sm' is loaded successfully.")
except OSError:
    print("SpaCy language model 'en_core_web_sm' not found. Downloading it now...")
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"], check=True)
    print("SpaCy language model 'en_core_web_sm' downloaded and ready!")

# Create a chatbot instance
try:
    chatbot = ChatBot(
        'SimpleBot',
        tagger_language='en_core_web_sm',  # Explicitly set the correct model name
        storage_adapter='chatterbot.storage.SQLStorageAdapter',
        logic_adapters=[
            'chatterbot.logic.MathematicalEvaluation',
            'chatterbot.logic.BestMatch'
        ]
    )
    print("ChatBot initialized successfully.")
except KeyError as e:
    print(f"Error initializing ChatBot: {e}")
    chatbot = None  # Safely handle the error to avoid undefined variable

# Train the chatbot with pre-loaded data if initialization succeeded
if chatbot:
    try:
        trainer = ChatterBotCorpusTrainer(chatbot)
        trainer.train('chatterbot.corpus.english')
        print("ChatBot trained successfully.")
    except Exception as e:
        print(f"Training error: {e}")

# Interact with the chatbot if initialization succeeded
if chatbot:
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("Bot: Goodbye!")
            break
        try:
            response = chatbot.get_response(user_input)
            print(f"Bot: {response}")
        except Exception as e:
            print(f"Error generating response: {e}")
