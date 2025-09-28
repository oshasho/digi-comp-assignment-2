import os

USER_FILE = "users.txt"
HISTORY_FILE = "history.txt"

# Create file if not exists
if not os.path.exists(USER_FILE):
    with open(USER_FILE, "w") as f:
        pass

# Check if user exists
def user_exists(username):
    with open(USER_FILE, "r") as f:
        for line in f:
            file_user, file_pass, credits = line.strip().split()
            if file_user == username:
                return True
    return False

# Update user credits in file
def update_credits(username, new_credits):
    lines = []
    with open(USER_FILE, "r") as f:
        for line in f:
            file_user, file_pass, credits = line.strip().split()
            if file_user == username:
                lines.append(f"{file_user} {file_pass} {new_credits}\n")
            else:
                lines.append(line)
    with open(USER_FILE, "w") as f:
        f.writelines(lines)

# Save booking history
def save_booking(username, classname):
    with open(HISTORY_FILE, "a") as f:
        f.write(f"{username} booked {classname}\n")

# View booking history
def view_booking(username):
    print("\n=== BOOKING HISTORY ===")
    found = False
    with open(HISTORY_FILE, "r") as f:
        for line in f:
            if line.startswith(username):
                print(line.strip())
                found = True
    if not found:
        print("No bookings yet.")


# Signup function
def signup():
    username = input("Enter username: ")
    if user_exists(username):
        print("Username already exists! Please choose another.")
        return

    password = input("Enter password: ")
    credits = 10  # default credits for new users

    with open(USER_FILE, "a") as f:
        f.write(f"{username} {password} {credits}\n")

    print(f"Signup successful! You have {credits} credits.")
    main_menu(username, credits)

# Login function
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open(USER_FILE, "r") as f:
        for line in f:
            file_user, file_pass, credits = line.strip().split()
            if file_user == username and file_pass == password:
                print(f"Login successful! Welcome, {username}.")
                return username, int(credits)

    print("Invalid username or password.")
    return None, 0

def topup(username, credits):
    print("\n=== TOP-UP CREDITS ===")
    print(f"Current credits: {credits}")
    try:
        amount = int(input("Enter number of credits to top-up: "))
        if amount <= 0:
            print("Invalid amount.")
            return credits  # do nothing
        credits += amount
        update_credits(username, credits)
        print(f"Top-up successful! Your new credits: {credits}")
    except ValueError:
        print("Please enter a valid number.")
    return credits

# Class booking menu
def class_menu(username, credits):
    while True:
        print(f"\n=== CLASS MENU (Credits: {credits}) ===")
        print("1. Yoga (2 credits)")
        print("2. Pilates (3 credits)")
        print("3. Dance (4 credits)")
        print("4. Back to Main Menu")
        choice = input("Choose an option: ")

        if choice == "1":
            cost, classname = 2, "Yoga"
        elif choice == "2":
            cost, classname = 3, "Pilates"
        elif choice == "3":
            cost, classname = 4, "Dance"
        elif choice == "4":
            break
        else:
            print("Invalid choice.")
            continue

        if choice in ["1", "2", "3"]:
            if credits >= cost:
                credits -= cost
                update_credits(username, credits)
                save_booking(username, classname)
                print(f"{classname} class booked! Remaining credits: {credits}")
            else:
                print("Not enough credits!")

    return credits

# Main Menu
def main_menu(username, credits):
    while True:
        print(f"\n=== MAIN MENU (User: {username}, Credits: {credits}) ===")
        print("1. Book a Class")
        print("2. View Booking History")
        print("3. Top-up Credits")
        print("4. Logout")

        choice = input("Choose an option: ")

        if choice == "1":
            credits = class_menu(username, credits)
        elif choice == "2":
            view_booking(username)
        elif choice == "3":
            credits = topup(username, credits)
        elif choice == "4":
            print("Logging out...")
            break
        else:
            print("Invalid choice.")

# Start program
def main():
    while True:
        print("\n=== CLASS PASS SYSTEM ===")
        print("1. Sign Up")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            signup()
        elif choice == "2":
            username, credits = login()
            if username:
                main_menu(username, credits)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
