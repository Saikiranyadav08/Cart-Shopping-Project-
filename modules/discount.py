coupons = {
    "SAVE10": 10,
    "SAVE20": 20,
    "WELCOME5": 5
}

def apply_discount(total):
    code = input("Enter coupon code (or press Enter to skip): ").upper()
    
    if code in coupons:
        discount_percent = coupons[code]
        discount_amount = (discount_percent / 100) * total
        final_total = total - discount_amount
        print(f"Coupon applied ✅ {discount_percent}% OFF")
        print(f"Discount: ₹{discount_amount:.2f}")
        print(f"Final Total: ₹{final_total:.2f}")
        return final_total
    elif code.strip() == "":
        print("No coupon applied.")
        return total
    else:
        print("Invalid coupon ❌")
        return total
