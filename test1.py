inventory = {
    "A100": {"item": "Keyboard", "category": "Electronics", "quantity": 12},
    "B200": {"item": "Mouse", "category": "Electronics", "quantity": 25},
    "C300": {"item": "Notebook", "category": "Office", "quantity": 40},
    "D400": {"item": "Chair", "category": "Furniture", "quantity": 8},
}

print("1. Look up item by code")
print("2. Search items by category")
print("3. Print total quantity by category")
print("4. Print all inventory")
print("5. Exit")
print("")

user_input = input("Please select an option. ")
user_input = user_input.strip()

if user_input == "1":
    user_code = input("Please enter the item code you are looking for: ")
    user_code = user_code.strip().casefold()

    found = False

    if not user_code:
        print("No item code entered.")
    else:
        for code, details in inventory.items():
            code = code.casefold()
            item = details["item"]
            cat = details["category"]
            quant = details["quantity"]

            if code == user_code:
                found = True
                print(f"{code.upper()}: {item}, {cat}, {quant} available")
        
        if not found:
            print("Item code not found.")

elif user_input == "2":
    user_cat = input("Please enter the category you are searching for: ")
    user_cat = user_cat.strip().casefold()

    found = False

    for code, details in inventory.items():
        item = details["item"]
        cat = details["category"].casefold()
        quant = details["quantity"]

        if user_cat == cat:
            found = True
            print(f"{code}: {item}, {quant} available")
        
    if not found:
        print("No items found in that category.")

elif user_input == "3":
    user_cat = input("Please enter the category: ")
    user_cat = user_cat.strip().casefold()

    found = False
    total_quant = 0

    for code, details in inventory.items():
        item = details["item"]
        cat = details["category"].casefold()
        quant = details["quantity"]

        if cat == user_cat:
            found = True
            total_quant = total_quant + quant
    
    if found:
        print(f"Total quantity for {user_cat.capitalize()}: {total_quant}")
    else:
        print("No items found in that category.")


elif user_input == "4":
    for code, details in inventory.items():
        item = details["item"]
        cat = details["category"]
        quant = details["quantity"]

        print(f"{code}: {item}, {cat}, {quant} available")

elif user_input == "5":
    print("Goodbye.")

else:
    print("Invalid choice.")