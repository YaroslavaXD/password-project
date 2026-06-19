checks = [450, 520, 480, 12000, 510, 490, 15000, 530]  # список чеков за день
average = sum(checks) / len(checks)  # считаем средний чек
sorted_checks = sorted(checks)  # сортируем чеки по возрастанию
n = len(sorted_checks)  # узнаем количество чеков
if n % 2 == 0:  # если количество чеков четное
    median = (sorted_checks[n // 2 - 1] + sorted_checks[n // 2]) / 2  #берем среднее двух чисел посередине
else: # если количество чеков нечетное
    median = sorted_checks[n // 2]  #берем центральный элемент
suspicious = []  #создаем пустой список для подозрительных чеков
for check in checks:  #перебираем все чеки
    if check > average * 3:  # проверяем больше ли чек среднего в 3 раза
        suspicious.append(check)  #добавляем подозрительный чек в список
print("Средний чек:", average)
print("Медиана:", median)
print("Подозрительные транзакции:", suspicious)