def length(list):
    print(len(list))

def print_elements(list):
    for i in list:
        print(i, end=" ")

def factorial(n):
    fact = 1
    i = 1
    while i <= n:
        fact = fact * i
        i += 1
    return fact

def converter(usd):
    print(usd * 85)


list = [1,2,3,4,5]

length(list)
print_elements(list)
print()
print(factorial(6))
converter(4)
