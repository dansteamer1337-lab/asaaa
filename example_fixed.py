import os
import sys


def calculate_sum(first_number, second_number):
    result = first_number + second_number
    return result


def main():
    x = 10
    y = 20
    print(calculate_sum(x, y))

    data = {"name": "Alice", "age": 30}
    # Проверяем наличие ключа перед обращением к нему
    if "phone" in data:
        print(data["phone"])
    else:
        print("Phone number is not available.")


if __name__ == "__main__":
    main()