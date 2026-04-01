# Multiple validations
user = {
    "name": "Alice",
    "age": 17
}

def validate_user(user):
    errors = []

    if "name" not in user or not user["name"].strip():
        errors.append("name must not be empty")

    if "age" not in user:
        errors.append("age is missing")
    else:
        try:
            age = int(user["age"])
            if age < 18:
                errors.append("age must be at least 18")
        except ValueError:
            errors.append("age must be a number")

    if errors:
        return errors  # список усіх помилок
    else:
        return ["ok"]  # всі перевірки пройдено

# Приклад
result1 = validate_user(user)
print(result1)     # ["age must be at least 18"]

user2 = {"name": "", "age": 16}
result2 = validate_user(user2)
print(result2)     # ["name must not be empty", "age must be at least 18"]

user3 = {"name": "Bob", "age": 20}
result3 = validate_user(user3)
print(result3)     # ["ok"]