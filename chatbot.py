def run_chatbot():

    # Dictionary mapping questions to responses
    responses = {
        # Greetings
        "hello": "Hello! How can I help you with your math tutoring today?",
        "hi": "Hi there! Ready to learn some math?",
        "hey": "Hey! What math problem can I help you with?",

        # General commands
        "help": "I can help you with Algebra, Geometry, Calculus, and Statistics. What do you need?",
        "thanks": "You're welcome! Keep practicing!",
        "thank you": "You're welcome! Keep practicing!",
        "bye": "Goodbye! Keep practicing your math!",

        # Basic Mathematics
        "what is 2 + 2": "2 + 2 = 4",
        "what is 5 * 5": "5 * 5 = 25",

        # Algebra
        "what is algebra": "Algebra is a branch of mathematics that uses letters and symbols to represent numbers.",
        "what is a variable": "A variable is a letter or symbol that represents an unknown value.",
        "what is an equation": "An equation is a mathematical statement showing that two expressions are equal.",
        "solve x + 5 = 10": "x = 5",
        "solve x - 3 = 7": "x = 10",
        "solve 2 * x = 10": "x = 5",

        # Geometry
        "what is geometry": "Geometry is the study of shapes, sizes, angles, and properties of space.",
        "what is a triangle": "A triangle is a shape with three sides and three angles.",
        "what is a square": "A square is a shape with four equal sides and four right angles.",
        "area of a square": "The area of a square is side × side.",
        "area of a rectangle": "The area of a rectangle is length × width.",
        "what is pi": "Pi is approximately equal to 3.14159.",

        # Calculus
        "what is calculus": "Calculus is the study of change, including derivatives and integrals.",
        "what is a derivative": "A derivative measures how quickly a function changes.",
        "what is an integral": "An integral is used to find areas and accumulated quantities.",
        "what is differentiation": "Differentiation is the process of finding the derivative of a function.",
        "what is integration": "Integration is the process of finding an integral.",

        # Statistics
        "what is statistics": "Statistics is the study of collecting, analyzing, and interpreting data.",
        "what is mean": "The mean is calculated by adding all values and dividing by the number of values.",
        "what is median": "The median is the middle value when data is arranged in order.",
        "what is mode": "The mode is the value that appears most frequently in a data set.",
        "what is probability": "Probability measures how likely an event is to happen."
    }

    print("--- Rule-Based AI Chatbot Initialized ---")
    print("Type 'exit' to quit the program.\n")

    while True:

        # Get user input
        user_input = input("You: ")

        # Clean input
        cleaned_input = user_input.strip().lower()

        # Exit command
        if cleaned_input == "exit":
            print("Chatbot: Goodbye! Keep practicing your math!")
            break

        # Keyword-based greetings
        if (
            "hello" in cleaned_input
            or "hi" in cleaned_input
            or "hey" in cleaned_input
        ):
            print("Chatbot: Hello! How can I help you with math?\n")
            continue

        # Simple math calculation
        try:
            if any(
                operator in cleaned_input
                for operator in ["+", "-", "*", "/"]
            ):
                result = eval(cleaned_input)
                print(f"Chatbot: The answer is {result}\n")
                continue

        except:
            pass

        # Find response in dictionary
        bot_response = responses.get(
            cleaned_input,
            "I'm sorry, I don't understand that command. Type 'help' for options."
        )

        # Display response
        print(f"Chatbot: {bot_response}\n")


# Start chatbot
if __name__ == "__main__":
    run_chatbot()
