"""Topic 60. Run it with:  python apps/budget.py"""
class Budget:
    def __init__(self, limit):
        self.limit = limit
        self.used = 0

    def check(self, text, max_chars=8000):
        if len(text) > max_chars:
            raise ValueError("Text is too long.")
        if self.used >= self.limit:
            raise RuntimeError("Daily limit reached.")
        self.used += 1

budget = Budget(limit=2)
for text in ["a", "b", "c"]:
    try:
        budget.check(text)
        print("sent", text)
    except RuntimeError as error:
        print(error)
