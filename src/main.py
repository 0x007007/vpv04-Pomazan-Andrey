import json


def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9


def run_tests_from_json():
    """Читает тестовые данные из JSON и прогоняет их через конвертер."""
    try:
        with open("examples/test_payloads.json", "r", encoding="utf-8") as f:
            data = json.load(f)  # ← читаем JSON из файла

        print("\n=== Тесты из JSON ===\n")

        print("Цельсий → Фаренгейт:")
        for c in data["celsius_to_fahrenheit"]:
            result = celsius_to_fahrenheit(c)
            print(f"  {c}°C = {result:.2f}°F")

        print("\nФаренгейт → Цельсий:")
        for f in data["fahrenheit_to_celsius"]:
            result = fahrenheit_to_celsius(f)
            print(f"  {f}°F = {result:.2f}°C")

    except FileNotFoundError:
        print("❌ Файл examples/test_payloads.json не найден")
    except json.JSONDecodeError:
        print("❌ Ошибка в формате JSON")


def main():
    print("=== Конвертер температуры ===")
    print("1) Цельсий → Фаренгейт")
    print("2) Фаренгейт → Цельсий")
    print("3) Запустить тесты из JSON")
    choice = input("Выберите вариант (1/2/3): ")

    if choice == "3":
        run_tests_from_json()
        return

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