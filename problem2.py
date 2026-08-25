
# Problem 2 — Python: Find and Improve Code
# Difficulty: Intermediate | 20–30 minutes
# def get_unique_users(users):
# result = []
# for user in users:
# if user["id"] not in result:
# result.append(user["id"])
# return result
# Ask: What is inefficient? Improve it and explain the time complexity.
# def get_unique_users(users):
# seen = set()
# result = []
# for user in users:
# if user["id"] not in seen:
# seen.add(user["id"])
# result.append(user["id"])
# return result
# Key concept: list membership is O(n); set membership is O(1) on average


users = [
    {"id": 1, "name": "Aamir"},
    {"id": 2, "name": "Ali"},
    {"id": 1, "name": "Aamir"},
    {"id": 3, "name": "Ahmed"}
]

def get_unique_users(users):
    seen = set()
    result = []

    for user in users:
        if user["id"] not in seen:
            seen.add(user["id"])
            result.append(user["id"])

    return result
print(get_unique_users(users))