# Инициализация глобальных списков для хранения данных
list = []  # Основной список, в который будут добавляться сгенерированные пароли
names = []  # Список исходных слов (имена, клички и т.д.)
temp_names = []  # Временный список для хранения вариаций слов с разным регистром
phoneNo = ''  # Переменная для хранения номера телефона

# Ввод даты рождения в формате ДДММГГГГ
dob = input("Date of birth(DDMMYYYY):")

# Проверка корректности формата даты рождения (должно быть ровно 8 цифр)
if len(dob) == 8:
    day = dob[:2]  # Первые 2 символа — день
    month = dob[2:4]  # Следующие 2 символа — месяц
    year = dob[4:]  # Последние 4 символа — год
else:
    # Если формат неверный — вывод ошибки и завершение программы
    print("Wrong format for DOB, make sure it is 8 numbers in DDMMYYYY")
    exit()

# Ввод номера телефона (может быть пустым)
phoneNo = input("Enter phone no:")


def ListOfImportantWords():
    """
    Функция для сбора важных слов от пользователя.
    Запрашивает у пользователя различную персональную информацию,
    которая может использоваться при генерации словаря паролей.
    Пустые строки в конце удаляются из списка.
    """
    names.append(input("First name:"))
    names.append(input("Surname:"))
    names.append(input("Nickname:"))
    print("\n")
    names.append(input("Partners name:"))
    names.append(input("Partners Nickname:"))
    print("\n")
    names.append(input("Pets name:"))
    names.append(input("Company name:"))
    print("\n")
    names.append(input("Childs name:"))
    names.append(input("Childs nickname:"))
    print("\n")
    names.append(input("City:"))
    names.append(input("Country:"))
    names.append(input("Favourite colour:"))
    print("Enter all other keywords: ")

    # Дополнительные ключевые слова до тех пор, пока пользователь не введёт пустую строку
    while True:
        inp = input()
        if inp == '':
            break
        names.append(inp)

    # Удаление случайно введённых пустых строк
    while '' in names:
        names.remove('')


def permute(inp):
    """
    Генерирует все возможные комбинации регистра букв в слове.
    Например, для слова 'cat' создаются варианты: 'cat', 'Cat', 'cAt', 'CA t' и т.д.
    Используется побитовая маска для перебора всех комбинаций.
    Результат добавляется в глобальный список temp_names.
    """
    n = len(inp)
    mx = 1 << n  # Общее количество комбинаций (2^n)
    inp = inp.lower()  # Приводим слово к нижнему регистру как основу

    for i in range(mx):
        combination = [k for k in inp]  # Создаём список символов
        for j in range(n):
            # Если j-й бит в числе i равен 1 — делаем символ заглавным
            if ((i >> j) & 1) == 1:
                combination[j] = inp[j].upper()
        # Собираем строку из списка символов
        temp = "".join(combination)
        temp_names.append(temp)


def WordListCreator(list):
    """
    Генерирует пароли, вставляя части даты рождения и номер телефона
    в каждую возможную позицию каждого слова из списка 'names'.
    Поддерживает вставку: дня, месяца, полного года и двух последних цифр года.
    Также добавляет сам номер телефона как отдельный пароль (если задан).
    """
    for word in names:
        # Для каждой позиции в слове (включая начало и конец)
        for i in range(0, len(word) + 1):
            list.append(word[:i] + day + word[i:])  # Вставка дня
            list.append(word[:i] + month + word[i:])  # Вставка месяца
            list.append(word[:i] + year + word[i:])  # Вставка года (4 цифры)
            if len(year) == 4:
                list.append(word[:i] + year[2:] + word[i:])  # Вставка года (2 последние цифры)
            list.append(word[:i] + phoneNo + word[i:])  # Вставка номера телефона
    # Добавляем номер телефона как отдельный элемент (если не пустой)
    if phoneNo != '':
        list.append(phoneNo)


def WriteToFile(list):
    """
    Записывает сгенерированный список паролей в текстовый файл 'wordlist.txt',
    по одному паролю на строку.
    """
    with open('wordlist.txt', 'w') as f:
        for item in list:
            f.write("%s\n" % item)


# Основной поток выполнения программы:

# Шаг 1: Сбор персональных данных
ListOfImportantWords()

# Шаг 2: Генерация всех вариантов регистра для каждого слова
for i in names:
    permute(i)

# Шаг 3: Объединение исходных слов и их вариаций с разным регистром
names = names + temp_names

# Шаг 4: Создание списка возможных паролей с вставкой даты и телефона
WordListCreator(list)

# Шаг 5: Запись результата в файл
WriteToFile(list)