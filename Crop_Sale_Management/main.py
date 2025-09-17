from services.auth_service import login
from services.crop_service import add_crop, list_crops
from utils.exceptions import AuthenticationError, UserNotFoundError, InvalidInputError

def main():
    print("🌾 Welcome to Crop Sales Management System 🌾")

    username = input("Enter username: ")
    password = input("Enter password: ")

    try:
        user = login(username, password)
        print(f"✅ Login successful! Welcome {user['role']} {user['name']}")

        if user["role"] == "Farmer":
            print("\n--- Farmer Dashboard ---")
            print("1. Add Crop\n2. List Crops")
            choice = input("Enter choice: ")

            if choice == "1":
                name = input("Crop name: ")
                qty = int(input("Quantity: "))
                price = float(input("Price: "))
                crop = add_crop(name, qty, price)
                print(f"✅ Crop added: {crop}")

            elif choice == "2":
                crops = list_crops()
                for c in crops:
                    print(c)

    except (AuthenticationError, UserNotFoundError, InvalidInputError) as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
