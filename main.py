with open("passwords.txt", "w", encoding="utf-8") as file:   #используем with open — файл сам закроется после блока
    file.write("admin:12345\n")  #записываем логин admin и пароль 12345
    file.write("user:qwerty\n")  #записываем логин user и пароль qwerty

login = input("Введите логин: ").strip() #пользователь вводит логин, strip убирает лишние пробелы
password = input("Введите пароль: ").strip() #пользователь вводит пароль, strip убирает лишние пробелы

with open("passwords.txt", "r", encoding="utf-8") as file: #открываем файл для чтения через with
    lines = file.readlines() #считываем все строки файла в список

found = False  #пока совпадений нет

for line in lines: #перебираем строки файла по очереди
    line = line.strip() #убираем символ новой строки \n
    parts = line.split(":")  #делим строку по : на логин и пароль

    if len(parts) != 2:  #проверяем что после split получилось 2 части
        continue #если нет пропускаем строку

    stored_login = parts[0].strip() #берём логин из файла
    stored_password = parts[1].strip() #берём пароль из файла

    if login == stored_login and password == stored_password: #если введённые данные совпали
        found = True #пользователь найден
        break  #сразу выходим из цикла, дальше искать не нужно

if found:  #eсли найдено совпадение
    print("Добро пожаловать,", login)   #разрешаем вход
else:   #если совпадений нет
    print("Непраильный  ввод")  #выводим ошибку