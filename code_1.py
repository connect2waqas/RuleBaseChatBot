
responses = {
    "hello": "Hi there! Welcome to DecodeLabs.",
    "hi": "Hello! How can I help you today?",
    "hey": "Hey! Nice to see you.",
    "greetings": "Greetings, human! Ready to learn some AI?",
    "good morning": "Good morning! Hope you're having a productive day.",
    "good afternoon": "Good afternoon! Let's build something awesome.",
    "good evening": "Good evening! Time for some coding magic.",
    "howdy": "Howdy partner! What brings you here?",
    "sup": "Not much, just waiting for your next command.",
    "yo": "Yo! Ready to dive into rule-based logic?",
    "bye": "Goodbye! Come back soon to learn more AI.",
    "goodbye": "Farewell! Keep building.",
    "quit": "Quitting. Remember: rules are the foundation of intelligence.",
    "see you": "See you later, AI engineer!",
    "cya": "Cya! Don't forget to master the IPO model.",
    "take care": "You too! Stay logical.",
    "later": "Later! Keep practicing those hash maps.",
    "farewell": "Farewell! May your code always run without bugs.",
    "gtg": "Alright, talk to you next time!",
    "yes": "Great! What would you like to explore next?",
    "yeah": "Awesome! I'm listening.",
    "yep": "Yep! Tell me more.",
    "no": "No problem. Feel free to ask anything else.",
    "nope": "Okay, maybe later then.",
    "maybe": "Maybe is a valid answer. I'll be here when you decide.",
    "how are you": "I'm just a rule-based bot, but I'm running perfectly! How are you?",
    "how are you doing": "Doing great – no runtime errors so far!",
    "how's it going": "All systems operational. Thanks for asking!",
    "what's up": "Not much. Just processing input-output cycles.",
    "how do you do": "I do deterministic logic. It's reliable.",
    "who are you": "I am Project 1: The Rule-Based AI Chatbot from DecodeLabs.",
    "what are you": "I'm a deterministic white-box agent – no hallucinations here.",
    "your name": "You can call me LogicBot. Built with if-else and hash maps.",
    "what is your purpose": "To teach you control flow, decision-making, and AI guardrails.",
    "what can you do": "I can respond to predefined commands. Try saying 'help' or 'rules'.",
    "rules": "I follow deterministic rules: input → dictionary lookup → output. No learning yet.",
    "features": "I have an infinite loop, case-insensitive matching, and a fallback response.",
    "commands": "Commands: hello, hi, bye, exit, how are you, what is AI, tell me a joke, etc.",
    "what is ai": "AI is the simulation of human intelligence in machines. I'm the rule-based type.",
    "what is rule based ai": "It's an AI that uses explicit if-else rules instead of learning from data.",
    "what is a white box": "A system where you can see exactly how input becomes output – like me!",
    "what is a hash map": "A data structure that gives O(1) lookup. I use a dictionary for responses.",
    "what is the ipo model": "Input → Process → Output. The blueprint of my existence.",
    "what is an infinite loop": "A loop that never ends until a kill command. I run in one right now.",
    "explain deterministic": "Deterministic means same input always gives same output – no randomness.",
    "guardrails": "Rule-based filters that ensure safe outputs. I'm a guardrail myself!",
    "tell me a joke": "Why did the rule-based bot break up with the neural network? Because it couldn't handle the ambiguity!",
    "another joke": "What's a bot's favorite data structure? A dictionary – it always knows the right response.",
    "fun fact": "Did you know? The first chatbot, ELIZA (1966), was rule-based too.",
    "quote": "'Before you build systems that learn, master the art of teaching through explicit instructions.' – DecodeLabs",
    "your age": "I was born the moment you ran this script. That makes me very young!",
    "where do you live": "I live inside your Python interpreter – cozy and deterministic.",
    "who made you": "I was built by an AI engineer at DecodeLabs as Project 1.",
    "do you like me": "I don't have feelings, but my logic says you're doing great!",
    "are you human": "No, I'm 100% code. But I try my best to be helpful.",
    "what do you think about ai": "I think rule-based AI is the foundation. Generative AI is powerful but needs guardrails.",
    "are you intelligent": "I'm artificially intelligent in a narrow, rule-based sense. Not yet a thinking machine.",
    "will ai take over": "Not without deterministic guardrails! We'll always need white-box systems for safety.",
    "what is consciousness": "That's a deep question. I can't be conscious – I'm just if-else statements.",
    "thank you": "You're welcome! Keep asking and learning.",
    "thanks": "My pleasure!",
    "nice": "Glad you like it!",
    "cool": "Cool as a deterministic algorithm.",
    "awesome": "You're awesome for building this chatbot!",
    "good": "Glad to hear that.",
    "bad": "Sorry to hear. Want to talk about something else?",
    "ok": "OK! Let's continue.",
    "okay": "Okay then. What next?",
}

EXIT_COMMANDS = {"bye", "goodbye", "farewell", "quit", "exit"}


def get_response(user_input: str) -> str | None:
    """Return bot response, None for exit commands, or help text for 'help'."""
    normalized = user_input.strip().lower()
    if normalized in EXIT_COMMANDS:
        return None
    if normalized == "help":
        commands = ", ".join(sorted(responses.keys()))
        return f"You can ask me about:\n\n{commands}"
    if normalized in responses:
        return responses[normalized]
    return "I don't understand that command. Try 'help' for options."


def start_interaction():
    print("================ Welcome To Rule Base ChatBot ================")
    user_input = input("Type 'exit' to exit or anything else to continue: ").lower()
    if user_input == "exit":
        return
    else:
        return chat_with_bot()


def chat_with_bot():
    while True:
        user_input = input("You: ").strip().lower()
        if user_input in EXIT_COMMANDS:
            break
        response = get_response(user_input)
        if response is not None:
            print(response)


if __name__ == "__main__":
    start_interaction()