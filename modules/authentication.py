users = {"saikiran": "1234", "chintu": "4321"}

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username] == password:
        print(f"Login successful! Welcome {username} 🎉")
        return True
    else:
        print("Invalid credentials ❌")
        return False
