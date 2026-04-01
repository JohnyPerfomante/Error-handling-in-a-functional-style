# Обробка користувача
class Ok:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Ok({self.value})"

    def map(self, func):
        try:
            return Ok(func(self.value))
        except Exception as e:
            return Error(str(e))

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
def parse_age(user):
    if "age" not in user:
        return Error("age not found")
    if not user["age"].isdigit():
        return Error("age is not a number")
    return Ok(int(user["age"]))


def check_age(age):
    if age > 18:
        return Ok(age)
    else:
        return Error("age must be greater than 18")