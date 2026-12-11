#1. Create a file shop.py and print a welcome message with the shop's name.
print("Welcome to Mama Amina's Shop!")
#2. Store 5 items and their prices in variables (e.g. sukuma 20, tomatoes 10, onions 15). Print each one as Sukuma: KES 20.
sukuma = 20
tomatoes = 10
onions = 15
carrots = 30
cabbage = 50

print("Sukuma: KES", sukuma)
print("Tomatoes: KES", tomatoes)
print("Onions: KES", onions)
print("Carrots: KES", carrots)
print("Cabbage: KES", cabbage)
#3. Ask the customer for their name and greet them, e.g. Karibu, Amina!
customer_name = input("Enter your name: ")

print(f"Karibu, {customer_name}!")
#4. Ask which item they want and how many. Work out the total and print it.
item = input("Which vegetable would you like? ").lower()

quantity = int(input("How many would you like? "))

prices = {
    "sukuma": 20,
    "tomatoes": 10,
    "onions": 15,
    "carrots": 30,
    "cabbage": 50
}

if item in prices and quantity > 0:
    total = prices[item] * quantity

    print("\nOrder Summary")
    print("Customer:", customer_name)
    print("Vegetable:", item.title())
    print("Quantity:", quantity)
    print("Total cost: KES", total)

else:
    print("Invalid vegetable or quantity.")

print("Thank you for shopping with us!")
