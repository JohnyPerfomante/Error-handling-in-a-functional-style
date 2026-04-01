# Ланцюжок обчислень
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


result = (
    safe_divide(10, 2)
    .map(lambda x: x * 2)
    .map(lambda x: x + 5)
)

print(result)  # Some(25.0)


# Приклад з помилкою (ділення на нуль)
result_error = (
    safe_divide(10, 0)
    .map(lambda x: x * 2)
    .map(lambda x: x + 5)
)

print(result_error)  # Nothing