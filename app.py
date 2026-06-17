def greet(name):
    """Return a friendly greeting message for the given name."""
    return f"Hello, {name}!"


def farewell(name):
    """Return a farewell message for the given name."""
    return f"Goodbye, {name}! See you soon."


if __name__ == "__main__":
    print(greet("World"))
    print(farewell("World"))
