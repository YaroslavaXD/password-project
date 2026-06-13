password = input("Введите пароль: ")  #просим пользователя написать пароль
score = 0  #тут будут храниться баллы
has_digit = False  #пока цифру не нашли
has_upper = False  #пока большую букву не нашли
has_lower = False  #пока маленькую букву не нашли
has_special = False  #пока спецсимвол не нашли
if len(password) > 8:  #если пароль длиннее 8 символов
    score += 1  #добавляем 1 балл
for symbol in password:  #проверяем каждый символ в пароле
    if symbol.isdigit():  #если это цифра
        has_digit = True  #запоминаем что цифра есть
    if symbol.isupper():  #если это большая буква
        has_upper = True  #запоминаем что большая буква есть
    if symbol.islower():  #если это маленькая буква
        has_lower = True  #запоминаем что маленькая буква есть
    if not symbol.isalnum():  #если это не буква и не цифра
        has_special = True  #значит это спецсимвол
if has_digit:  #если цифра есть
    score += 1  #даем балл
if has_upper:  #если большая буква есть
    score += 1  #даем балл
if has_lower:  #если маленькая буква есть
    score += 1  #даем балл
if has_special:  #если спецсимвол есть
    score += 1   #даем балл
if "qwerty" in password or "123" in password:  #если есть слабая комбинация
    score -= 2  #убираем 2 балла
if score < 0:  #если баллов меньше 0
    score = 0  #делаем 0
print("Балл:", score, "/5")  #показываем сколько баллов
if score <= 2:  #если от 0 до 2
    print("Слабый пароль.")  #пароль слабый
elif score <= 4:  #если 3 или 4
    print("Средний.")  #пароль средний
else:  # если 5
    print("Надежный.")  #пароль надежный