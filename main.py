#с 1 по 5 происходит одно и тоже действие
file = open("passwords.txt", "w") #создаем и открываем файл
file.write("admin:12345\n") #пароль записываем в файл
file.write("user:qwerty\n") #имя пользователя записываем  файл
file.write("hacker:0000\n") # логин:пароль
file.close() #файл закрывается

login = input("Введите логин: ") #пользователь водит логин
password = input("Введите пароль: ") #пользователь вводит пароль

file = open("passwords.txt", "r") #опять открываем файл,но теперь читаем строки
lines = file.readlines() #читаем весь файл
file.close() #закрываем файл

found = False #ищем совпадения,совпадений нет

for line in lines:  #перебираем элементы списка,превращает элементы списка в логины и пароли
    line = line.strip()  #убираем перенос строки
    parts = line.split(":")  #делим на логин и пароль

    stored_login = parts[0] #берем логин
    stored_password = parts[1] #берем пароль

    if login == stored_login and password == stored_password: #проверяем совпал ли логин и пароль
        found = True #ищем совпадения,совпадения найдены

if found: #если все найдено то
    print("Доступ разрешен. Добро пожаловать,", login) #выводим этот текст
else:
    print("ОШИБКА: Неверные учетные данные") #иначе выподим этот текст