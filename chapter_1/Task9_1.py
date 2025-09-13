def second_largest(numbers):
    return sorted(set(numbers))[-2]

# Пример использования
nums = [1, 2, 3, 4, 5]
result = second_largest(nums)
print(result)  # Выведет: 4

