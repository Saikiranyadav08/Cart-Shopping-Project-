from modules.authentication import login
from modules.cart import add_to_cart, remove_from_cart, view_cart
from modules.products import view_products, search_product
from modules.checkout import checkout
from modules.history import view_history
from modules.utils import show_menu

def main():
    print("===== Welcome to Shopping Cart System =====")
    
    if not login():
        print("Exiting program ❌")
        return
    
    cart = []
    while True:
        show_menu()
        choice = input("Enter your choice: ")
        
        if choice == "1":
            view_products()
        elif choice == "2":
            add_to_cart(cart)
        elif choice == "3":
            remove_from_cart(cart)
        elif choice == "4":
            view_cart(cart)
        elif choice == "5":
            checkout(cart)
        elif choice == "6":
            view_history()
        elif choice == "7":
            search_product()
        elif choice == "8":
            print("Thank you for using Shopping Cart System 🙏")
            break
        else:
            print("Invalid choice ❌ Try again.")

if __name__ == "__main__":
    main()
