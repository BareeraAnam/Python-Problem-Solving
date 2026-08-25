# Difficulty: Intermediate | 30 minutes
# const orders = [
# { id: 1, customer: "Aamir", amount: 1000, status: "paid" },
# { id: 2, customer: "Ali", amount: 500, status: "pending" },
# { id: 3, customer: "Aamir", amount: 700, status: "paid" }
# ];
# Task: Implement getCustomerSummary(orders). Ignore pending orders and return each customer's total
# and paid-order count.
# [
# { customer: "Aamir", total: 1700, orders: 2 }
# ]

orders = [
    {"id": 1, "customer": "Aamir", "amount": 1000, "status": "paid"},
    {"id": 2, "customer": "Ali", "amount": 500, "status": "pending"},
    {"id": 3, "customer": "Aamir", "amount": 700, "status": "paid"}
]


def get_customer_summary(orders):
    summary = {}

    for order in orders:
        if order["status"] != "paid":
            continue

        customer = order["customer"]

        if customer not in summary:
            summary[customer] = {
                "total": 0,
                "orders": 0
            }

        summary[customer]["total"] += order["amount"]
        summary[customer]["orders"] += 1

    result = []

    for customer, data in summary.items():
        result.append({
            "customer": customer,
            "total": data["total"],
            "orders": data["orders"]
        })

    return result


print(get_customer_summary(orders))