#importing generatebill 
import generatebill as bill

def update_inventory(inventory, file_path):
    """
    description:
        Saves the updated inventory list into a file.
    parameters:
        inventory (list): List of shoe items, where each item contains shoe details.
        file_path (str): The path to the inventory file.
    return type:
        None
    """
    try:
        with open(file_path, "w") as file:
            for product in inventory:
                # Convert each element to string and join by comma
                line = ",".join(str(field) for field in product)
                file.write(line + "\n")
    except Exception as e:
        print("Failed to update inventory file: {}".format(e))

def sell_product(inventory,file_path):
    """
    description:
        Handles selling shoes to customers, applies discounts, updates inventory, 
        and creates a receipt.
    parameters:
        inventory (list): List of shoes with details like name, brand, quantity, etc.
        file_path (str): Path to the inventory file for saving updates.
    return type:
        None
    """
    while True:
        cart = []
        buyer = None
        print("Type exit in any field to exit to main menu.")

        while True:
            shoe_name = input("Enter the name/brand of the shoe: ")
            #to check if given shoe is available or not
            if shoe_name.lower() == "exit":
                break
            available = False

            matches = []
            for index, product in enumerate(inventory):
                shoename =  product[0]
                brand = product[1]
                in_stock = product[2]
                price = product[3]

                #to find using either name or brand
                if shoe_name.lower() in shoename.lower() or shoe_name.lower() in brand.lower():
                    matches.append((index, shoename, brand))
                    available = True
                    

            if available:
                print("All the available shoe of your brand are:")
                #Adding option to similar brand shoes
                for i, (idx, shoename, brand) in enumerate(matches, start=1):
                    print("{}. {} ({})".format(i, shoename, brand))

                try:
                    #to choose between the shoes of same brand
                    choice = int(input("Enter the number of the shoe you want to purchase: "))
                    if choice < 1 or choice > len(matches):
                        print("Invalid selection.")
                        continue
                    #-1 is used, because index starts from 0 but we have given index as 1
                    selected_index = matches[choice - 1][0]
                    print("Current quantity is {}".format(inventory[selected_index][2]))
                    #this is used to check if user inputed exit
                    quantity_string = input("Enter the quantity of the shoe:")
                    if quantity_string.lower() == "exit":
                        break

                    #validation check
                    try:
                        quantity = int(quantity_string)
                    except:
                        print("Please enter proper number.")
                        continue

                    if quantity < 0:
                        print("Enter positive value")
                        continue

                    if quantity > in_stock:
                        print("There are not enough in stock.")
                        continue
                    
                    #discount check
                    product = inventory[selected_index]
                    origin = product[4]

                    discount = 0
                    if quantity > 10:
                        discount += 5
                        if origin.lower() == "domestic":
                            discount += 7

                    totalprice = quantity * price
                    discountamt = totalprice * (discount/100)
                    finalprice = totalprice - discountamt
                    
                    #to print amounts
                    print("Discount applied: {}%".format(discount))
                    print("Total price: Rs. {}".format(totalprice))
                    print("Discount amount: Rs. {}".format(discountamt))
                    print("Final price to be paid: Rs. {}".format(finalprice))

                    if buyer is None:
                        buyer = input("Enter buyer's name: ")
                        if buyer.lower() == "exit":
                            break
                    #buyer name for file

                    cart.append({
                        "index": selected_index,
                        "product": product.copy(),  
                        "quantity": quantity,
                        "price": price,
                        "discount": discount,
                        "discountamt": discountamt,
                        "finalprice": finalprice,
                        "origin": origin
                    })

                    more = input("Do you want to add another shoe? (yes/no): ").lower()
                    if more == "no" or more == "exit":
                        break
                    elif more == "yes":
                        continue
                    else:
                        print("Enter correct value:")
                        continue

                except ValueError:
                    print("Please enter a valid number.")
                    continue
            if not available:
                print("The shoe given shoe isn't available in our store")
                choice = input("Do you want to try again? (yes/no): ").lower()
                if choice == "no" or choice == "exit":
                    break
                elif choice == "yes":
                    continue
                else:
                    print("Enter correct value.")
                    continue
        if cart:
            seller = "SpeedzWear Store"
            receipt_text = bill.generate_bill(cart, seller, buyer)

            print("Here is your receipt:")
            print(receipt_text)

            #file saved in folder
            bill.save_sales_receipt(receipt_text, buyer)
            print("Receipt saved in 'sales' folder.\n")

            # Now update the inventory in one go
            for item in cart:
                inventory[item["index"]][2] -= item["quantity"]

            update_inventory(inventory, file_path)

        again = input("Do you want to sell more shoes? (yes/no): ").lower()
        if again == "no" or again == "exit":
            break


def restock(inventory,file_path):
    """
    description:
        Adds more stock to existing shoes in the inventory and generates a restock receipt.

    parameters:
        inventory (list): List of current shoe items in stock.
        file_path (str): File path to update the inventory after restocking.
    return type:
        None
    """
    seller = input("Enter seller name: ")
    cart = []

    while True:
        shoe_name = input("Enter the shoe name which you want to update: ")
        if shoe_name.lower() == "exit":
            break
        matches = []
        available = False

        #incase of same brand or name. To make different 
        for index, product in enumerate(inventory):
            shoename =  product[0]
            brand = product[1]

            if shoe_name.lower() in shoename.lower() or shoe_name.lower() in brand.lower():
                matches.append((index, shoename, brand))
                available = True

        if not available:
            #check if shoe is available or not
            print("This shoe doesn't exist. If you want to add new shoe use Add new item.")
            choice = input("Please try again (yes/no): ").lower()
            if choice == "no" or choice == "exit":
                break
            else:
                continue

        print("All the available shoe of your brand are:")
        #Adding option to similar brand shoes
        for i, (idx, shoename, brand) in enumerate(matches, start=1):
            print("{}. {} ({})".format(i, shoename, brand))
        try:
            #to choose between the shoes of same brand
            choice = int(input("Enter the number of the shoe you want to restock: "))
            if choice < 1 or choice > len(matches):
                print("Invalid selection.")
                continue
            #-1 is used, because index starts from 0 but we have given index as 1
            selected_index = matches[choice - 1][0]
            print("Current quantity is {}".format(inventory[selected_index][2]))

            try:
                #validation check
                quantity = int(input("Enter the quantity of the shoe to add: "))
            except ValueError:
                print("Please enter a proper number.")
                continue

            if quantity < 0:
                print("Enter positive value.")
                continue

            product = inventory[selected_index]
            cart.append({
                "index": selected_index,
                "product": product.copy(),
                "quantity": quantity,
                "price": product[3],  
                "finalprice": 0 
            })

        except ValueError:
            print("Please enter a valid number.")
            continue

        choice = input("Do you want to add another shoe(yes/no): ")
        if choice.lower() == "no":
            break
        else:
            continue
        
    if cart:
        # Update inventory quantities
        for item in cart:
            inventory[item["index"]][2] += item["quantity"]

        # Generate receipt
        buyer = "SpeedzWear" 
        receipt_text = bill.generate_bill_purchase(cart, seller, buyer)
        print("\nRestock Receipt:\n")
        print(receipt_text)

        bill.save_purchase_receipt(receipt_text, seller)
        print("Restock receipt saved in 'Purchase record' folder.\n")

        # Update inventory file
        update_inventory(inventory, file_path)


def addShoe(inventory,file_path):
    """
    description:
        Adds a completely new shoe item to the inventory. Prevents duplicates and 
        generates a receipt for the addition.
    parameters:
        inventory (list): The current inventory list.
        file_path (str): The path where the inventory is stored and updated.
    return type:
        None
    """
    seller = input("Enter seller name: ")
    cart = []
    check_origins = ["domestic", "international"]

    while True:
        try:
            shoe_name = input("Enter the shoe name: ")
            brand = input("Enter the brand name: ")
            stock = int(input("Enter the quantity of shoe: "))
            price = int(input("Enter the price for the new shoe: "))
            while True:
                origin = input("Enter the origin of the shoe (domestic/international): ").lower()
                if origin in check_origins:
                    break
                else:
                    print("Invalid origin. Please enter one of the following: (domestic/international)")

            exists = False
            for product in inventory:
                if product[0].lower() == shoe_name.lower() and product[1].lower() == brand.lower():
                    print("This shoe already exists! Use 'Restock Shoes' instead.")
                    exists = True
                    break
            if exists:
                continue


            #adding the new shoe in the inventory
            new_shoe = [shoe_name, brand, stock, price, origin]

            cart.append({
                "product": new_shoe,
                "quantity": stock,
                "price": price,
                "finalprice": stock * price
            })

            inventory.append(new_shoe)

            print("Shoe has been added successfully")

        except ValueError:
            #validation check
            print("Please enter proper number on quantity and price.")
        except Exception as e:
            print("unexpected error occured",e)


        choice = input("Add another shoe? (yes/no): ").lower()
        if choice == "no":
            break
        elif choice == "exit":
            break
        else:
            # Continue to add another shoe
            continue

    if cart:
        buyer = "SpeedzWear"  # For purchase receipt, buyer can be the seller
        receipt_text = bill.generate_bill_purchase(cart, seller, buyer)
        print("\nAdd Shoe Receipt:\n")
        print(receipt_text)

        bill.save_purchase_receipt(receipt_text, seller)
        print("Add shoe receipt saved in 'Purchase record' folder.\n")

        # Update inventory file after all additions
        update_inventory(inventory, file_path)
