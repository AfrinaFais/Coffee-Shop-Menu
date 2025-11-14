drinks={
    1:{"name":"Espresso","price": 2.50},
    2:{"name":"Americano","price":3.00},
    3:{"name":"Latte","price":2.50},
    4:{"name":"Cappuccino","price":3.00},
    5:{"name":"Macchiato","price":2.50},
    6:{"name":"Mocha","price":3.50},
    7:{"name":"Flat White","price":2.50}
}

sizes={
    1:{"size":"Medium","extra":0.00},
    2:{"size":"Large","extra":1.00},
    3:{"size":"XL","extra":1.50}
}

service={
    1:{"type":"Eat-in","charge":0.00},
    2:{"type":"Take-away","charge":1.00}
}


def displayDrinksMenu():
    for key ,value in drinks.items():
        print(f"{key}.{value['name']} -{value['price']}")

def validateDrink(choice):
    if choice not in drinks:
        print("Invalid drink choice. Please try again.")
        return False

    else:
        print(f"You have selected: {drinks[choice]['name']} -{drinks[choice]['price']}")
        return True
print("Choose your drink....")
displayDrinksMenu()

drinkChoice=int(input("Choose a drink:"))
isDrinkExist=validateDrink(drinkChoice)

if not isDrinkExist:
    exit()

selectedDrinks = [drinkChoice]

def displaySizes():
    for key,value in sizes.items():
        print(f"{key}.{value['size']} +{value['extra']}")

def validateSize(choice):
    if choice not in sizes:
        print("Invalid size choice. Try again.")
        return False
    else:
        print(f"You have selected: {sizes[choice]['size']} +{sizes[choice]['extra']}")
        return True
    
print("Choose your size....")
displaySizes()
sizeChoice=int(input("Pick a size:"))


isSizeExist=validateSize(sizeChoice)

if not isSizeExist:
    exit()

def displayServices():
    for key,value in service.items():
        print(f"{key}.{value['type']} +{value['charge']}")


while True:
    print("\n Choose another drink? (yes/no)")
    anotherDrink=input().lower()
    if anotherDrink=='yes':
        displayDrinksMenu()
        drinkChoice=int(input("Choose a drink:"))
        isDrinkExist=validateDrink(drinkChoice)
        if isDrinkExist:
            selectedDrinks.append(drinkChoice)
            print(f"Added {drinks[drinkChoice]['name']} to your order.")
    elif anotherDrink=='no':
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")


    
print("Choose your service....")
displayServices()
serviceChoice=int(input("Choose service type:"))

totalDrinkPrice = 0
print("\n Your selected drinks:")
for drink in selectedDrinks:
    drinkPrice=drinks[drink]['price']
    print(f"Drink:{drinks[drink]['name']} - £{drinkPrice}")
    totalDrinkPrice += drinkPrice


sizeExtra=sizes[sizeChoice]['extra']
serviceCharge=service[serviceChoice]['charge']
totalPrice= totalDrinkPrice + sizeExtra + serviceCharge

print(f"\n Your order:")

print(f"Size:{sizes[sizeChoice]['size']} - £{sizeExtra}")
print(f"Service:{service[serviceChoice]['type']} - £{serviceCharge}")
print(f"Total Price: £{totalPrice:.2f}")