import json
from datetime import datetime

HISTORY_FILE = "transactions.json"

def save_transaction(cart, total):
    transaction = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": [f"{item['name']} x{item['quantity']}" for item in cart],
        "total": total
    }
    try:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)
    except FileNotFoundError:
        history = []
    
    history.append(transaction)
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def view_history():
    try:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)
            if not history:
                print("No transactions found ❌")
                return
            print("\n===== Transaction History =====")
            for i, t in enumerate(history, start=1):
                print(f"{i}. Time: {t['time']} | Items: {', '.join(t['items'])} | Total: ₹{t['total']}")
            print("===============================")
    except FileNotFoundError:
        print("No transactions found ❌")
