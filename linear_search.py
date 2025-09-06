
def linear_search(arr,n):
    for i in   arr :
        if(i == n):
            return 1
            break
        else :
            continue
    return 0
def array_i(n):
    arr = []
    for i in range(n):
        a = int(input(f"Enter Array Element {i+1}  "))
        arr.append(a)
    return arr
n = int(input("Enter Size : "))
arr = array_i(n)
r = int(input("Enter Number to be searched " ))
f = linear_search(arr,n)
if(f == 1):
    print("Element Present")
else:
    print("Element Absent ")    

