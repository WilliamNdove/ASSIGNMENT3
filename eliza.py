import re
import random


class CustomEliza:
    def __init__(self):
        # Pronoun reflection rules
        self.reflections = {
            "i am": "you are",
            "i was": "you were",
            "i": "you",
            "i'm": "you are",
            "i've": "you have",
            "i'll": "you will",
            "my": "your",
            "me": "you",
            "am": "are",
            "you are": "i am",
            "your": "my"
        }

        # Custom response patterns (5+ rules as required)
        self.patterns = {
            r"hello|hi|hey": [
                "Hello! How are you feeling today?",
                "Hi there! What's on your mind?"
            ],
            r"my name is (\w+)": [
                "Nice to meet you, {0}! How can I help you?"
            ],
            r"i feel (.*)": [
                "Why do you feel {0}?",
                "Can you tell me more about feeling {0}?"
            ],
            r"i am (.*)": [
                "Why do you think you are {0}?",
                "What makes you say you are {0}?"
            ],
            r"because (.*)": [
                "I see. Tell me more about why {0}."
            ],
            r"(.*) mother (.*)": [
                "Tell me more about your mother."
            ],
            r"i need (.*)": [
                "Why do you need {0}?",
                "What would having {0} do for you?"
            ],
            r"quit|exit|bye": [
                "Goodbye! Take care!"
            ]
        }

        self.default_responses = [
            "I see. Please continue.",
            "That's interesting. Tell me more.",
            "How does that make you feel?"
        ]

    def reflect(self, text):
        """Reflect pronouns in the text"""
        text = text.lower()
        for pattern, replacement in self.reflections.items():
            text = text.replace(pattern, replacement)
        return text

    def respond(self, user_input):
        """Generate a response based on pattern matching"""
        user_input = user_input.lower().strip()

        # Check each pattern
        for pattern, responses in self.patterns.items():
            match = re.match(pattern, user_input)
            if match:
                response = random.choice(responses)
                if match.groups():
                    reflected = self.reflect(match.groups()[0])
                    response = response.format(reflected)
                return response

        return random.choice(self.default_responses)


# Create chatbot instance
eliza_chatbot = CustomEliza()


def get_eliza_response(user_input: str) -> str:
    """Get response from ELIZA chatbot"""
    return eliza_chatbot.respond(user_input)


if __name__ == "__main__":
    print("=" * 50)
    print("ELIZA Chatbot - Custom Rule-Based Version")
    print("=" * 50)
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["quit", "exit", "bye"]:
            response = get_eliza_response(user_input)
            print(f"ELIZA: {response}")
            break

        response = get_eliza_response(user_input)
        print(f"ELIZA: {response}")
        print()