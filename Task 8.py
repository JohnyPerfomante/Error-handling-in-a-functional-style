# Safe функції
class Ok:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Ok({self.value})"

    def map(self, func):
        return Ok(func(self.value))


class Error:
    def __init__(self, message):
        self.message = message

    def __repr__(self):
        return f"Error({self.message})"

    def map(self, func):
        return self


def safe_divide(a, b):
    if b == 0:
        return Error("division by zero")
    else:
        return Ok(a / b)

# Приклад
result1 = safe_divide(10, 2)
print(result1)  # Ok(5.0)

result2 = safe_divide(10, 0)
print(result2)  # Error(division by zero)

result3 = safe_divide(10, 2).map(lambda x: x * 2).map(lambda x: x + 5)
print(result3)  # Ok(15.0)

result4 = safe_divide(10, 0).map(lambda x: x * 2).map(lambda x: x + 5)
print(result4)  # Error(division by zero)