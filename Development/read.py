def read_sales_data(file_path):
    #created an empty list
    item_list = []
    try:
        #opened file in read mode
        with open(file_path,"r") as file:
            for line in file:
                #spliting with ,
                line = line.split(',')
                #replacing \n with none
                line[-1]=line[-1].replace("\n","")
                line[2] = int(line[2])
                line[3] = int(line[3])
                item_list.append(line)
            return item_list
    except FileNotFoundError:
        #if file not found shows this
        print("File not found")
        #give empty list instead of none
        return []
