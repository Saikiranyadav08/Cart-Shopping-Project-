from modules.discount import apply_discount
from modules.history import save_transaction

def checkout(cart):
    if not cart:
        print("Your cart is empty 🛒")
        return
    
    total = sum(item['price'] * item['quantity'] for item in cart)
    print("\n===== Checkout =====")
    for item in cart:
        print(f"- {item['name']} x{item['quantity']} = ₹{item['price'] * item['quantity']}")
    print(f"Subtotal: ₹{total}")
    
    total = apply_discount(total)

    confirm = input("Do you want to confirm purchase? (yes/no): ").lower()
    if confirm == "yes":
        save_transaction(cart, total)
        print(f"Purchase successful 🎉 Total: ₹{total}")
        cart.clear()
    else:
        print("Checkout cancelled ❌")
