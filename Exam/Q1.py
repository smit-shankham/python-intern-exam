L = [1,2,3,4,5,6,7,8,9,10]

def min_of_list(lst):
    if not lst:
        return None  
    min_value = lst[0]
    for i in lst:
        if i < min_value:
            min_value = i
    return min_value

def max_of_list(lst):
    if not lst:
        return None  
    max_value = lst[0]
    for i in lst:
        if i > max_value:
            max_value = i
    return max_value

def average_of_list(lst):
    if not lst:
        return None  
    for i in lst:
        total = 0
        total += i
    return total / len(lst)

print(min_of_list(L))  
print(max_of_list(L))
print(average_of_list(L))