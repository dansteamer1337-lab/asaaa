import os, sys

def calculate_sum(a, b):
    result = a + b
    return result

def main():
    x = 10
    y = 20
    unused_variable = "I'm not used"
    print(calculate_sum(x, y))

    data = {"name": "Alice", "age": 30}
    print(data["phone"])  # Потенциальная ошибка: ключ 'phone' может не существовать

if __name__ == "__main__":
    main()
