# Products with codes, names, prices (in SAR), and stock
products = {
    'A1': {'name': 'Water', 'price': 2.0, 'stock': 20},
    'A2': {'name': 'Cola', 'price': 3.5, 'stock': 15},
    'B1': {'name': 'Chips', 'price': 4.0, 'stock': 12},
    'B2': {'name': 'Chocolate', 'price': 5.5, 'stock': 10},
    'C1': {'name': 'Sandwich', 'price': 8.0, 'stock': 8},
    'C2': {'name': 'Cookies', 'price': 6.0, 'stock': 14},
    'D1': {'name': 'Coffee', 'price': 4.5, 'stock': 18},
    'D2': {'name': 'Tea', 'price': 3.0, 'stock': 15},
    'E1': {'name': 'Energy Drink', 'price': 6.5, 'stock': 9},
    'E2': {'name': 'Juice', 'price': 5.0, 'stock': 11}
}

# User's money
balance = 0.0

def show_menu():
    """Show all products"""
    print("\n" + "="*50)
    print("VENDING MACHINE - PRODUCTS")
    print("="*50)
    print("Code  Name           Price(SAR)  Stock")
    print("-"*50)
    
    for code, item in products.items():
        if item['stock'] > 0:
            print(f"{code:5} {item['name']:15} SAR{item['price']:5.1f}    {item['stock']:3d}")
        else:
            print(f"{code:5} {item['name']:15} [SOLD OUT]")

def get_money():
    """Add money to balance"""
    global balance
    
    print(f"\nYour current balance: SAR{balance:.2f}")
    
    while True:
        try:
            money = input("Enter amount to add (SAR) or '0' to stop: ")
            
            # Check if user wants to stop
            if money == '0':
                if balance > 0:
                    return 'done'
                else:
                    print("You need to add money first!")
                    continue
            elif money.lower() == 'exit':
                return 'exit'
            
            money = float(money)
            
            if money <= 0:
                print("Enter positive amount!")
                continue
            
            balance += money
            print(f"Added: SAR{money:.2f}")
            print(f"New balance: SAR{balance:.2f}")
            
        except:
            print("Enter valid number!")

def choose_product():
    """Let user select a product"""
    global balance
    
    while True:
        show_menu()
        print(f"\nYour balance: SAR{balance:.2f}")
        
        code = input("\nEnter product code (or 'add', 'exit'): ").strip().upper()
        
        if code == 'EXIT':
            return 'exit'
        elif code == 'ADD':
            result = get_money()
            if result == 'exit':
                return 'exit'
            continue
        
        if code not in products:
            print("Invalid code! Try again.")
            continue
        
        product = products[code]
        
        if product['stock'] <= 0:
            print(f"Sorry, {product['name']} is sold out!")
            continue
        
        if balance < product['price']:
            need = product['price'] - balance
            print(f"Not enough! Need SAR{need:.1f} more")
            
            add = input("Add money? (yes/no): ").lower()
            if add == 'yes':
                result = get_money()
                if result == 'exit':
                    return 'exit'
            continue
        
        print(f"\nProduct: {product['name']}")
        print(f"Price: SAR{product['price']:.1f}")
        confirm = input("Buy this? (yes/no): ").lower()
        
        if confirm == 'yes':
            balance -= product['price']
            product['stock'] -= 1
            
            print(f"\n✓ Enjoy your {product['name']}!")
            print(f"Remaining balance: SAR{balance:.2f}")
            
            # Ask if want to buy more
            more = input("Buy another item? (yes/no): ").lower()
            if more != 'yes':
                return 'done'
        else:
            print("Cancelled")
            continue

def main():
    """Main program"""
    print("\n" + "="*50)
    print("WELCOME TO VENDING MACHINE")
    print("="*50)
    print("Instructions:")
    print("- Product codes: A1, A2, B1, B2, C1, C2, D1, D2, E1, E2")
    print("- Type 'add' to add money anytime")
    print("- Type 'exit' to quit")
    print("="*50)
    
    # Get initial money
    print("\n--- ADD MONEY ---")
    while True:
        result = get_money()
        if result == 'exit':
            if balance > 0:
                print(f"\nReturning SAR{balance:.2f}")
            print("\nThank you! Goodbye!")
            return
        elif result == 'done':
            break
    
    # Buy products
    result = choose_product()
    
    # Give change
    if balance > 0:
        print(f"\nTake your change: SAR{balance:.2f}")
    
    print("\nThank you for using the vending machine!")

# Start the program
if __name__ == "__main__":
    main()