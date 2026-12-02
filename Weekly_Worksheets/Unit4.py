# Unit 4 Consolidate - Task 1
# Simple inventory management system using variables, lists and CSV file handling.

import csv
from pathlib import Path

FILE_PATH = Path(__file__).parent / "inventory.csv"
inventory = []


def load_inventory():
    """Load previously saved products from the CSV file."""
    global inventory

    if FILE_PATH.exists():
        try:
            with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                inventory = [
                    {
                        "name": row["name"],
                        "quantity": int(row["quantity"]),
                        "price": float(row["price"])
                    }
                    for row in reader
                ]
        except (ValueError, KeyError, OSError):
            print("Error: Could not load inventory data.")


def save_inventory():
    """Save all current products to a CSV file."""
    try:
        with open(FILE_PATH, "w", newline="", encoding="utf-8") as file:
            fields = ["name", "quantity", "price"]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(inventory)
        print("Inventory saved successfully.")
    except OSError:
        print("Error: Could not save inventory data.")


def add_product():
    """Ask for product details and add a product."""
    name = input("Enter product name: ").strip()
    if not name:
        print("Product name cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
        if quantity < 0 or price < 0:
            print("Quantity and price cannot be negative.")
            return

        inventory.append({"name": name, "quantity": quantity, "price": price})
        save_inventory()
        print("Product added successfully.")
    except ValueError:
        print("Please enter valid numbers for quantity and price.")


def display_inventory():
    """Display every product currently stored."""
    if not inventory:
        print("Inventory is empty.")
        return

    print("\n--------- INVENTORY ---------")
    for product in inventory:
        print("Product:", product["name"])
        print("Quantity:", product["quantity"])
        print("Price: £", format(product["price"], ".2f"))
        print("-----------------------------")


def update_product():
    """Find a product by name and update its quantity and price."""
    name = input("Enter product name to update: ").strip()

    for product in inventory:
        if product["name"].lower() == name.lower():
            try:
                quantity = int(input("Enter new quantity: "))
                price = float(input("Enter new price: "))
                if quantity < 0 or price < 0:
                    print("Quantity and price cannot be negative.")
                    return

                product["quantity"] = quantity
                product["price"] = price
                save_inventory()
                print("Product updated successfully.")
                return
            except ValueError:
                print("Please enter valid numbers.")
                return

    print("Product not found.")


def main():
    """Run the inventory menu until the user chooses Exit."""
    load_inventory()

    while True:
        print("\n===== INVENTORY MANAGEMENT =====")
        print("1. Add Product")
        print("2. Display Inventory")
        print("3. Update Product")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            display_inventory()
        elif choice == "3":
            update_product()
        elif choice == "4":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please select 1 to 4.")


if __name__ == "__main__":
    main()
