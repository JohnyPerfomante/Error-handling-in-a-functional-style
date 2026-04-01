# Map для Option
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

# Приклад
def safe_divide(a, b):
    if b == 0:
        return Nothing()
    else:
        return Some(a / b)

result1 = safe_divide(10, 2).map(lambda x: x + 5)
print(result1)  # Some(10.0)

result2 = safe_divide(10, 0).map(lambda x: x + 5)
print(result2)  # Nothing