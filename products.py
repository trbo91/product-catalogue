products = [{"name": "Red shoe", "price": 50}, {"name": "Blue hat", "price": 20}]

def add_product(name, price):
    products.append({"name": name, "price": price})

for p in products:
    print(p["name"], p["price"])