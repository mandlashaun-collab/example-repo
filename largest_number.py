def largest_number(integers):
    if len(integers) == 1:          
        return integers[0]
    
    maxnum = largest_number(integers[1:])  
    if integers[0] > maxnum:
        return integers[0]
    else:
        return maxnum



largest_number([1, 4, 5, 3])
