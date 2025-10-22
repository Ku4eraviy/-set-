#Задание 9. Проверка подмножества
#Создай два множества.
#Проверь, является ли одно множество подмножеством другого (issubset()).
#Выведи True или False.

numbers1 = {3, 4, 5}
numbers2 = {3, 4, 5, 6, 7}
result = numbers1.issubset(numbers2)
print(result)