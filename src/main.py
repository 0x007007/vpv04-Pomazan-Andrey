def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9


def main():
    print("=== Конвертер температуры ===")
    print("1) Цельсий → Фаренгейт")
    print("2) Фаренгейт → Цельсий")
    choice = input("Выберите вариант (1/2): ")

    value = float(input("Введите значение: "))

    if choice == "1":
        result = celsius_to_fahrenheit(value)
        print(f"{value}°C = {result:.2f}°F")
    elif choice == "2":
        result = fahrenheit_to_celsius(value)
        print(f"{value}°F = {result:.2f}°C")
    else:
        print("Неверный выбор")


if __name__ == "__main__":
    main()