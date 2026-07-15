from datetime import datetime


def greet(name):
    return f"Hi {name}, welcome! Right now it's {datetime.now()}."


if __name__ == "__main__":
    user = "World"
    print(greet(user))
