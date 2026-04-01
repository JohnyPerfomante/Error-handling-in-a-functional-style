# Data processing pipeline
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

# Функції для pipeline
def parse_amount(tx):
    """Перетворює amount у int"""
    try:
        value = int(tx["amount"])
        return Ok(value)
    except ValueError:
        return Error(f"invalid amount: {tx['amount']}")


def check_positive(amount):
    """Перевіряє, що amount > 0"""
    if amount > 0:
        return Ok(amount)
    else:
        return Error(f"amount not positive: {amount}")

# Pipeline обробки списку транзакцій
transactions = [
    {"amount": "100"},
    {"amount": "abc"},
    {"amount": "200"},
    {"amount": "-50"}
]

results = []
errors = []

for tx in transactions:
    result = parse_amount(tx).flat_map(check_positive)
    if isinstance(result, Ok):
        results.append(result.value)
    else:
        errors.append(result.message)

total = sum(results)

print("Valid amounts:", results)
print("Errors:", errors)
print("Total:", total)