# Safe функція з Option
class Some:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Some({self.value})"

    def map(self, func):
        return Some(func(self.value))


class Nothing:
    def __repr__(self):
        return "Nothing"

    def map(self, func):
        return self


def safe_divide(a, b):
    if b == 0:
        return Nothing()
    else:
        return Some(a / b)


# Приклад
print(safe_divide(10, 2))  # Some(5.0)
print(safe_divide(10, 0))  # Nothing

result = safe_divide(10, 2).map(lambda x: x * 3)
print(result)  # Some(15.0)