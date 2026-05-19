"""Greeting helpers used by the command line demo and tests."""


def build_greeting(name: str = "World") -> str:
    """Return a friendly greeting for a non-empty name."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("name must not be empty")

    return f"Hello, {cleaned_name}!"


if __name__ == "__main__":
    print(build_greeting())
