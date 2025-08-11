def generate_greeting(name: str) -> str:
    if not name:
        return "Hello, Stranger!"
    return f"Hello, {name}! Welcome to our Flask app."
