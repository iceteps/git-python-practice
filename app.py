from datetime import datetime


def greet(name):
    return f"Greetings, {name}! Timestamp: {datetime.now()}"


if __name__ == "__main__":
    user = "World"
    print(greet(user))
