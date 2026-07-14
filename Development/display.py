def display_product_data(product_data):
    
        print("-"*30+"Welcome SpeedzWear Shop"+"-"*30+"\n")
        print("Products Information: ")
        print("|"+"-"*83+"|")
        print("| Shoe Type            |  Brand          |  In Stock |  Price     |  Origin         |")
        print("|"+"-"*83+"|")
        for product in product_data:
            #accessing data inside the list
            shoe_type = product[0]
            brand = product[1]
            in_stock = product[2]
            price = product[3]
            shoe_origin = product[4]

            #formating the table and using index to get the value
            print("| {:<20} | {:<15} | {:<9} | {:<10} | {:<15} |".format(shoe_type, brand, in_stock, price, shoe_origin))
        print("|"+"-"*83+"|")
