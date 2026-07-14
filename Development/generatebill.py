import datetime

def generate_bill(cart, seller, buyer):
    """
    description:
        generates a sales receipt for the items purchased by a buyer.
        it includes item details, quantity, discounts, tax, and total.
    parameters:
        cart (list): A list of dictionaries containing product details and quantity.
        seller (str): Name of the seller or store.
        buyer (str): Name of the customer who bought the items.
    return type:
        str: A formatted string representing the final receipt.
    """
    time = datetime.datetime.now()
    date = time.strftime("%B %d, %Y")
    clock = time.strftime("%I:%M %p")

    receipt = ""
    receipt += "\n{:^45}\n".format("SpeedzWear")
    receipt += "{:^45}\n".format("Kathmandu, Nepal")
    receipt += "{:^45}\n".format("Phone: 01666666")
    receipt += "\nDate: {:<30} {:>10}\n\n".format(date, clock)
    receipt += "-" * 45 + "\n"
    receipt += "{:<5} {:<25} {:>10}\n".format("QTY", "ITEM", "AMT")
    receipt += "-" * 45 + "\n"

    total_price = 0
    total_discount = 0

    for item in cart:
        quantity = item["quantity"]
        product = item["product"]
        name = product[0]
        brand = product[1]
        line_price = quantity * item["price"]
        discount_amt = item["discountamt"]

        receipt += "{:<5} {:<25} {:>10.2f}\n".format(quantity, "{} ({})".format(name, brand), line_price)

        total_price += line_price
        total_discount += discount_amt

    subtotal = total_price - total_discount
    tax = subtotal * 0.10
    total = subtotal + tax

    receipt += "-" * 45 + "\n"
    receipt += "{:<30} {:>10.2f}\n".format("Subtotal", subtotal)
    receipt += "{:<30} {:>10.2f}\n".format("Discount", total_discount)
    receipt += "{:<30} {:>10.2f}\n".format("Tax (10%)", tax)
    receipt += "-" * 45 + "\n"
    receipt += "{:<30} {:>10.2f}\n".format("Total", total)

    receipt += "\nSold by: {}\n".format(seller)
    receipt += "Buyer: {}\n".format(buyer)
    receipt += "\n{:^45}\n".format("Thank you for visiting!")

    return receipt

def generate_bill_purchase(cart, seller, buyer):
    """
    description:
        generates a receipt for shoes purchased by the store from a supplier.
        this is used for restocking or adding new items.
    parameters:
        cart (list): A list of new or restocked shoe entries with quantity and price.
        seller (str): The supplier's name or person delivering the stock.
        buyer (str): The name of the buyer (in this case, the store).
    return type:
        str: A formatted string representing the purchase receipt.
    """
    now = datetime.datetime.now()
    date = now.strftime("%d/%m/%Y")
    time = now.strftime("%I:%M:%S %p")

    receipt = ""
    receipt += "\n{:^40}\n".format("RECEIPT OF PURCHASE")
    receipt += "{:^40}\n".format("SPEEDZWEAR")
    receipt += "{:^40}\n".format("Kathmandu, Nepal")
    receipt += "{:^40}\n".format("Tel: 01666666")
    receipt += "-" * 40 + "\n"
    receipt += "{:<20}{:>20}\n".format(date, time)
    receipt += "-" * 40 + "\n"
    receipt += "{:<5}{:<25}{:>8}\n".format("QTY", "ITEM", "AMT")
    receipt += "-" * 40 + "\n"

    subtotal = 0
    for item in cart:
        quantity = item["quantity"]
        product = item["product"]
        price = item["price"]
        line_total = quantity * price
        receipt += "{:<5}{:<25}{:>8.2f}\n".format(quantity, f"{product[0]} ({product[1]})", line_total)
        subtotal += line_total

    receipt += "-" * 40 + "\n"
    receipt += "Total {:>32}Rs. {:.2f}\n".format("", subtotal)
    receipt += "-" * 40 + "\n"
    receipt += "Paid {:>33}Rs. {:.2f}\n".format("", subtotal)
    receipt += "-" * 40 + "\n"
    receipt += "Sold by: {}\n".format(seller)
    receipt += "Buyer: {}\n".format(buyer)
    receipt += "-" * 40 + "\n"
    receipt += "{:^40}\n".format("THANK YOU!")

    return receipt


def save_sales_receipt(receipt_text, buyer):
    """
    description:
        saves the sales receipt text to a file inside the 'Sales record' folder.
    parameters:
        receipt_text (str): The text content of the receipt.
        buyer (str): Name of the buyer to personalize the file name.
    return type:
        None
    """
    #calling time to make file unique despite having same customer name
    time = datetime.datetime.now().strftime("%H%M%S")
    filename = "Sales record/{}_{}.txt".format(buyer,time)

    with open(filename, "w") as file:
        file.write(receipt_text + "\n\n")

def save_purchase_receipt(receipt_text, seller):
    """
    description:
        saves the purchase receipt text to a file inside the 'Purchase record' folder.
    parameters:
        receipt_text (str): The text content of the receipt.
        seller (str): Name of the supplier to personalize the file name.
    return type:
        None
    """
    #calling time to make file unique despite having same customer name
    time = datetime.datetime.now().strftime("%H%M%S")
    filename = "Purchase record/{}_{}.txt".format(seller,time)

    with open(filename, "w") as file:
        file.write(receipt_text + "\n\n")

def print_receipt(receipt_text):
    """
    description:
        Prints the provided receipt text to the screen.

    parameters:
        receipt_text (str): The formatted receipt string to be displayed.

    return type:
        None
    """
    print(receipt_text)
