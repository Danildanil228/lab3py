import random

def generate_numbers_file(filename, N=10):

    print(f"Создание файла {filename} с {N} числами...")

    with open(filename, 'w', encoding='utf-8') as f:
        for i in range(N):
            number = random.uniform(-100, 100)
            f.write(f"{number:.2f}\n")  # с 2 знаками после запятой

    print(f"Файл {filename} успешно создан!")


def file_difference(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        #  строки в числа
        numbers = []
        for line in lines:
            line = line.strip()
            if line:  # если строка не пустая
                try:
                    numbers.append(float(line))
                except ValueError:
                    print(f"Предупреждение: строка '{line}' не является числом и будет пропущена")

        if len(numbers) < 2:
            raise ValueError(f"Файл должен содержать как минимум 2 числа, найдено: {len(numbers)}")

        first_number = numbers[0]
        last_number = numbers[-1]
        difference = first_number - last_number

        print(f"Первое число: {first_number:.2f}")
        print(f"Последнее число: {last_number:.2f}")
        print(f"Разность: {first_number:.2f} - {last_number:.2f} = {difference:.2f}")

        return difference

    except FileNotFoundError:
        print(f"Ошибка: Файл {filename} не найден!")
        return None


if __name__ == "__main__":
    print("module1")

    # тестовый файл
    generate_numbers_file("test_numbers.txt", 5)

    # разность
    result = file_difference("test_numbers.txt")
    if result is not None:
        print(f"Результат: {result:.2f}")