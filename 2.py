#Задание 2. Проверка элемента
#Создай множество.
#Попроси пользователя ввести значение и проверь, есть ли оно в множестве.
#Выведи True или False.

numbers = {1, 2, 3, 4, 5}
user_number = int(input("Enter a number: "))
if user_number in numbers:
    print(True)
else:
    print(False)