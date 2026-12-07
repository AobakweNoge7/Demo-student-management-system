
from datetime import date


def get_positive_integer(message):
    """
    Ask the user for a positive whole number.
    Repeats until valid input is provided.
    """

    while True:
        value = input(message).strip()

        try:
            number = int(value)

            if number > 0:
                return number

            print("Enter a number greater than zero.")

        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_optional_date(message, current_value=None):
    """
    Collect a date using YYYY-MM-DD format.

    Pressing Enter keeps the current value.
    Typing CLEAR removes an optional date.
    """

    while True:
        value = input(message).strip()

        if value == "":
            return current_value

        if value.upper() == "CLEAR":
            return None

        try:
            return date.fromisoformat(value)

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")


def get_optional_text(message, current_value=None):
    """
    Collect optional text.

    Pressing Enter keeps the existing value.
    Typing CLEAR removes it.
    """

    value = input(message).strip()

    if value == "":
        return current_value

    if value.upper() == "CLEAR":
        return None

    return value
