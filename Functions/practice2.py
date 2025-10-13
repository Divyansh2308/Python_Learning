def sum_natural_numbers(n):
    if(n == 0):
        return 0
    
    return sum_natural_numbers(n-1) + n

print(sum_natural_numbers(10))