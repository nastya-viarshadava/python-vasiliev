def sum_odd_numbers(n):
    return sum(range(1, 2*n, 2))

# Пример использования
result = sum_odd_numbers(3)
print(result)  # Выведет: 25 (1+3+5+7+9 = 25)
