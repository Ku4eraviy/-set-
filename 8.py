#Задание 8. Симметричная разность
#Создай два множества.
#Найди элементы, которые есть только в одном из множеств (symmetric_difference() или ^).
#Выведи результат.

numbers1 = {3, 4, 5}
numbers2 = {6, 4, 5}
results = numbers1.symmetric_difference(numbers2)
print(results)