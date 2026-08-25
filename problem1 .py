# Problem 1 — 
# Python: Order Processing
# Difficulty: Intermediate | 30–40 minutes
# orders = [
# {"id": 1, "customer": "Aamir", "amount": 1200, "status": "paid"},
# {"id": 2, "customer": "Ali", "amount": 500, "status": "pending"},
# {"id": 3, "customer": "Aamir", "amount": 800, "status": "paid"},
# {"id": 4, "customer": "Ahmed", "amount": 1500, "status": "paid"},
# {"id": 5, "customer": "Ali", "amount": 700, "status": "paid"},
# ]
# Task: Ignore unpaid orders, calculate total spending and paid-order count per customer, and sort by total
# spending descending.
# Expected output:
# [
# {"customer": "Aamir", "total": 2000, "orders": 2},
# {"customer": "Ahmed", "total": 1500, "orders": 1},
# {"customer": "Ali", "total": 700, "orders": 1},
# ]


orders = [
{"id": 1, "customer": "Aamir", "amount": 1200, "status": "paid"},
{"id": 2, "customer": "Ali", "amount": 500, "status": "pending"},
{"id": 3, "customer": "Aamir", "amount": 800, "status": "paid"},
{"id": 4, "customer": "Ahmed", "amount": 1500, "status": "paid"},
{"id": 5, "customer": "Ali", "amount": 700, "status": "paid"},
]

totals = {}

for order in orders:
    if order["status"] != "paid":
        continue
    customer  = order ["customer"]

    if customer not in totals:
        totals[customer] = {"total":0, "orders": 0}

    totals[customer]["total"] += order["amount"]
    totals[customer]["orders"] += 1

result = []
for customer, data in totals.items():
    result.append({
        "customer": customer,
        "total": data["total"],
        "orders":data["orders"]
    })
 
result.sort(key= lambda x: x["total"], reverse=True)
print(result)

