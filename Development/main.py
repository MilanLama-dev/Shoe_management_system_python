import operations as op
import display as dis
import read as r

#passing file location as parameter
a = r.read_sales_data('Products_data.txt')

while True:
    #option to run what functions
    choice = input("The available option are: \n 1. Display Inventory \n 2. Buy product \n 3. Sell product \n 4. Quit \n(1/2/3/4): ")

    #calling the display product data
    if(choice == "1"):
        dis.display_product_data(a)
    elif(choice == "2"):
        #option to restock or buy new shoe. 
        option = input("Buying Options: \n 1.Buy existing Product \n 2.Add new item \n 3.Exit \n (1/2/3): ")
        if option == "1":
            print("Current Stock")
            #calling the display function
            dis.display_product_data(a)
            #calling the restock function
            op.restock(a,'Products_data.txt')
        elif(option == "2"):
            #calling addshoe function
            op.addShoe(a,'Products_data.txt')
        elif(option == "3"):
            break
        else:
            #check if given option is correct or not
            print("Enter correct value")
    elif(choice == "3"):
        #calling the display function
        dis.display_product_data(a)
        #calling sell product
        op.sell_product(a,'Products_data.txt')
    elif(choice == "4"):
        #print this thank you message
        print("Thank you for visiting SpeedzWear")
        break
    else:
        #check if given option is correct or not
        print("Enter correct value")
    
    

