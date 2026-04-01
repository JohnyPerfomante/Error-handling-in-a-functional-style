# Pipeline без try/except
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


def safe_divide(a, b):
    if b == 0:
        return Error("division by zero")
    else:
        return Ok(a / b)


# Pipeline без try/except
def safe_pipeline(x):
    return (
        safe_divide(x, 2)
        .map(lambda x: x + 10)
        .flat_map(lambda x: safe_divide(x, 0))
    )


# Приклад
result = safe_pipeline(10)
print(result)  # Error(division by zero)

# Що буде результатом? Результат pipeline буде - Error("division by zero")
# Де зупиниться pipeline? Pipeline зупиняється на першій помилці, тобто на кроці flat_map(lambda x: safe_divide(x, 0)). Все, що йде після помилки (якщо додавати ще .map або .flat_map), не виконається, бо Error.map() та Error.flat_map() повертають саму помилку без обчислень.