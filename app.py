from datetime import datetime


def greet(name):
    return f"Hello, {name}! The current time is {datetime.now()}"


if __name__ == "__main__":
    user = "World"
    print(greet(user))
