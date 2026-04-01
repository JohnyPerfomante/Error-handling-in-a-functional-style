# Обробка файлу
import os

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

# Для read_file.py
def read_file(name):
    if not os.path.exists(name):
        return Error("file not found")
    
    with open(name, "r", encoding="utf-8") as f:
        content = f.read()
    return Ok(content)

# Приклад
# Файл існує
result1 = read_file("example.txt")
print(result1)  # Ok("вміст файлу...") або Error, якщо файл відсутній

# Файл не існує
result2 = read_file("missing.txt")
print(result2)  # Error("file not found")

result3 = read_file("example.txt").map(lambda s: s.upper())
print(result3)  # Ok(весь текст великими літерами) або Error