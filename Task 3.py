# Реалізація Option
class Some:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Some({self.value})"

    # Метод map дозволяє застосувати функцію до значення
    def map(self, func):
        return Some(func(self.value))


class Nothing:
    def __repr__(self):
        return "Nothing"

    # map для Nothing нічого не робить
    def map(self, func):
        return self

# Приклад
def safe_divide(a, b):
    if b == 0:
        return Nothing()
    else:
        return Some(a / b)


result1 = safe_divide(10, 2)  # Some(5.0)
result2 = safe_divide(10, 0)  # Nothing

print(result1)  # Some(5.0)
print(result2)  # Nothing

result3 = safe_divide(10, 2).map(lambda x: x * 2)
print(result3)  # Some(10.0)