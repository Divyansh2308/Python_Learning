def reverse_printing(n):
    if(n == 0):
        return
    print(n)
    reverse_printing(n-1)

reverse_printing(7)