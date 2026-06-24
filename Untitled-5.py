def calsum(n):
    if(n==0):
        return 0 
    return calsum(n-1)+n

print(calsum(5))
 
def sum_list(items, idx):
    if idx == len(items):
        return 0
    return items[idx] + sum_list(items, idx + 1)

no = [1, 2, 3, 4, 5]
print(sum_list(no, 0))