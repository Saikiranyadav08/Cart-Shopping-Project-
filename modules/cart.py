from modules.products import get_product_by_id

def add_to_cart(cart):
    """
    Add multiple different products at the same time.
    Quantity for each product is automatically 1.
    Example input: 2,3,5
    """
    raw = input("Enter product IDs to add (format: id,id,...): ")
    try:
        ids = [int(pid.strip()) for pid in raw.split(",")]
        for pid in ids:
            product = get_product_by_id(pid)
            if product:
                for item in cart:
                    if item['id'] == pid:
                        item['quantity'] += 1
                        print(f"Added 1 more {product['name']} ✅")
                        break
                else:
                    cart.append({"id": pid, "name": product['name'], "price": product['price'], "quantity": 1})
                    print(f"Added {product['name']} ✅")
            else:
                print(f"Invalid product ID {pid} ❌")
    except Exception:
        print("⚠️ Invalid format. Use: id,id,...")

def remove_from_cart(cart):
    """
    Remove multiple different products at the same time.
    Decreases quantity by 1 or removes completely if quantity = 1.
    Input format: 2,3,5
    """
    if not cart:
        print("Cart is empty ❌")
        return
    view_cart(cart)
    raw = input("Enter product IDs to remove (format: id,id,...): ")
    try:
        ids = [int(pid.strip()) for pid in raw.split(",")]
        for pid in ids:
            for item in cart:
                if item['id'] == pid:
                    if item['quantity'] > 1:
                        item['quantity'] -= 1
                        print(f"Removed 1 {item['name']} from cart ❌")
                    else:
                        cart.remove(item)
                        print(f"Removed {item['name']} from cart ❌")
                    break
            else:
                print(f"Product ID {pid} not found in cart ❌")
    except Exception:
        print("⚠️ Invalid format. Use: id,id,...")

def view_cart(cart):
    """
    Display all items in the cart with quantities and total price.
    """
    if not cart:
        print("Your cart is empty 🛒")
        return
    print("\n===== Your Cart =====")
    for item in cart:
        print(f"- {item['name']} x{item['quantity']} = ₹{item['price']} × {item['quantity']} = ₹{item['price'] * item['quantity']}")
    print("=====================")
