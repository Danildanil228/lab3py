import string

def create_sample_text_file(filename, text=None):
    if text is None:
        text = """Жили были старик со старухой у самого 
        синего моря, старик рыбачил 33 года, старуха просила 
        все что захочет, вот когда старуха последнее желание 
        загадала рыбка махнула хвостом, и уплыла в море, 
        а старуха осталась с старым корытом"""

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(text)

    print(f"Текстовый файл {filename} создан")


def text_analyzer(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()

        # Подсчет слов
        words = [word.strip(string.punctuation) for word in text.split()]
        words = [word for word in words if word]  # - пустые строки
        word_count = len(words)

        # Подсчет цифр
        digit_count = sum(1 for char in text if char.isdigit())


        lines = text.split('\n')
        line_count = len([line for line in lines if line.strip()])

        print(f"Статистика файла {filename}:")
        print(f"- Количество слов: {word_count}")
        print(f"- Количество цифр: {digit_count}")

        return word_count, digit_count

    except FileNotFoundError:
        print(f"Ошибка: Файл {filename} не найден!")
        return None, None
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return None, None



if __name__ == "__main__":
    print("module2")

    #тестовый файл
    create_sample_text_file("test_text.txt")

    # анализ текста
    words, digits = text_analyzer("test_text.txt")
    if words is not None and digits is not None:
        print(f"Итог: {words} слов, {digits} цифр")