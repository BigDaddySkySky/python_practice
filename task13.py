# Create the following functions:
# look_up_item(inventory):
# search_by_category(inventory):
# total_by_category(inventory):
# print_all_inventory

inventory = {
    "A100": {"item": "Keyboard", "category": "Electronics", "quantity": 12},
    "B200": {"item": "Mouse", "category": "Electronics", "quantity": 25},
    "C300": {"item": "Notebook", "category": "Office", "quantity": 40},
    "D400": {"item": "Chair", "category": "Furniture", "quantity": 8},
}

def look_up_item(inventory):
    # user input
    ui = input("Please enter the item code you are looking for: ")
    # clean input
    ci = ui.strip().casefold()
    found = False

    if not ci:
        print("Item code not entered.")
        return None
    for code, details in inventory.items():
        # code searchable
        cs = code.casefold()
        i = details["item"]
        c = details["category"]
        q = details["quantity"]
        
        
        if ci == cs:
            found = True
            print(f"{code.upper()}: {i}, {c}, {q} available")
            return None
        
    if not found:
        print("Item not found")
        return None


def search_by_category(inventory):
    # user category
    uc = input("Please enter the category you are searching for: ")
    # clean category
    cc = uc.strip().casefold()

    found = False

    if not uc:
        print("No input received.")
        return None

    for code, details in inventory.items():
        c = details["category"]
        # search category
        sc = c.casefold()
        i = details["item"]
        q = details["quantity"]

        if cc == sc:
            found = True
            print(f"{code}: {i}, {q} available")

        
    if not found:
        print(f"No items of type {uc}. ")
        return None


def total_by_category(inventory):
    print("Please enter the category you would like totaled. ")
    print("Current available options are: ")

    seen = set()

    for code, details in inventory.items():
        c = details["category"]
        if c not in seen:
            print(c)
            seen.add(c)
    print()
    uc = input()
    cc = uc.strip().casefold()

    found = False

    # total quantity
    tq = 0

    if not uc:
        print("No input received. ")
        return None
    
    for code, details in inventory.items():
        c = details["category"]
        sc = c.strip().casefold()
        q = details["quantity"]

        if sc == cc:
            found = True
            tq = tq + q
        
    if found:
        print(f"Total quantity for {cc.capitalize()}: {tq} ")
        return None
    else:
        print("No items were found. ")
        return None

def print_all_inventory(inventory):
    for code, details in inventory.items():
        co = code
        i = details["item"]
        ca = details["category"]
        q = details["quantity"]

        print(f"{co}: {i}, {ca}, {q} available. ")
    
    return None

def print_menu():
    print("Welcome.")
    print("Please make a selection: ")
    print("1. Look up item by code")
    print("2. Search items by category")
    print("3. Total of items by category")
    print("4. Print all inventory")
    print("5. Exit")
    print()


while True:

    print_menu()

    ui = input().strip()

    if ui == "1":
        look_up_item(inventory)

    elif ui == "2":
        search_by_category(inventory)

    elif ui == "3":
        total_by_category(inventory)

    elif ui == "4":
        print_all_inventory(inventory)

    elif ui == "5":
        print("Goodbye")
        break

    else:
        print("Incorrect input.")
