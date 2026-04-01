# FlatMap
class Ok:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Ok({self.value})"

    def map(self, func):
        return Ok(func(self.value))

    def flat_map(self, func):
        return func(self.value)


class Error:
    def __init__(self, message):
        self.message = message

    def __repr__(self):
        return f"Error({self.message})"

    def map(self, func):
        return self

    def flat_map(self, func):
        return self

# Приклад
def safe_divide(a, b):
    if b == 0:
        return Error("division by zero")
    else:
        return Ok(a / b)

def divide_by_2(x):
    return safe_divide(x, 2)

result1 = safe_divide(10, 2).flat_map(divide_by_2)
print(result1)  # Ok(2.5)

result2 = safe_divide(10, 0).flat_map(divide_by_2)
print(result2)  # Error(division by zero)