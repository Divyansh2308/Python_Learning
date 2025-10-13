def print_elements(list, i=0):
    if(i == len(list)):
        return

    print(list[i], end = " ")
    print_elements(list, i+1)

list = [2,3,4,5,1,4,5,6,]
print_elements(list)