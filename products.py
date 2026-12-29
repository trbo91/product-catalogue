products = [{"name": "Red shoe", "price": 50}, {"name": "Blue hat", "price": 20}]

def add_product(name, price):
    if not name or price <= 0:
        raise ValueError("Name and a positive price are required")
    products.append({"name": name, "price": price})

for p in products:
    print(p["name"], p["price"])

    add_product("Hat", -5)