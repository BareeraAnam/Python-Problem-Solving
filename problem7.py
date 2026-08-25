# Difficulty: Intermediate | 20 minutes
# Scenario: A dashboard takes 5–10 seconds to load because it needs three independent APIs.
# async function loadDashboard() {
# const users = await fetch("/api/users");
# const orders = await fetch("/api/orders");
# const products = await fetch("/api/products");
# return { users, orders, products };
# }
# Ask: Identify the problem, explain how you would investigate it, and improve it.
# async function loadDashboard() {
# const [users, orders, products] = await Promise.all([
# fetch("/api/users"),
# fetch("/api/orders"),
# fetch("/api/products")
# ]);
# return { users, orders, products };
# }
# Key insight: independent requests can execute concurrently instead of waiting sequentiall


import asyncio


async def fetch(url):
    print(f"Fetching {url}")
    await asyncio.sleep(2)  
    return f"Data from {url}"


async def load_dashboard():
    users, orders, products = await asyncio.gather(
        fetch("/api/users"),
        fetch("/api/orders"),
        fetch("/api/products")
    )

    return {
        "users": users,
        "orders": orders,
        "products": products
    }


result = asyncio.run(load_dashboard())
print(result)