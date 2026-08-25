# products = [
#     {"id": 101, "name": "Laptop"},
#     {"id": 102, "name": "Mouse"},
#     {"id": 101, "name": "Laptop"},
#     {"id": 103, "name": "Keyboard"},
#     {"id": 102, "name": "Mouse"},
#     {"id": 104, "name": "Monitor"}
# ]
# Task

# Create a function called get_unique_products(products) that removes duplicate product IDs and returns only the unique IDs.
products = [
    {"id": 101, "name": "Laptop"},
    {"id": 102, "name": "Mouse"},
    {"id": 101, "name": "Laptop"},
    {"id": 103, "name": "Keyboard"},
    {"id": 102, "name": "Mouse"},
    {"id": 104, "name": "Monitor"}
]

def get_unique_products(products):

    seen = set ()
    result =[]

    for product in products:
        if product[
            "id"] not in seen:
            seen.add(product["id"])
            result.append(product["id"])
    
    return result

print(get_unique_products(products))

    



