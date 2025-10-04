products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Smartphone", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 2000},
    {"id": 4, "name": "Shoes", "price": 1500},
    {"id": 5, "name": "Watch", "price": 3000},
    {"id": 6, "name": "Backpack", "price": 1200}
]

def get_product_by_id(pid):
    return next((p for p in products if p['id'] == pid), None)

def view_products():
    print("\n===== Available Products =====")
    for p in products:
        print(f"{p['id']}. {p['name']} - ₹{p['price']}")
    print("==============================")

def search_product():
    keyword = input("Enter product name to search: ").lower()
    found = [p for p in products if keyword in p['name'].lower()]
    if found:
        print("\nSearch Results:")
        for p in found:
            print(f"- {p['name']} - ₹{p['price']}")
    else:
        print("No products found ❌")
