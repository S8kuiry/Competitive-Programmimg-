def binary_search(arr,r):
    start = 0
    stop = len(arr) - 1
    while start <= stop:
        mid = (start + stop)//2
        if(arr[mid] == r):return 1
        elif r > arr[mid]:
            start = mid+1
        else:
            stop = mid-1
    return 0
def array_i(n):
    arr = []
    for i in range(n):
        a = int(input("Enter Element :"))
        arr.append(a)
    return arr
n = int(input("Enter array size :" ))
arr = array_i(n)
r =  int(input("Enter array element to be searched :" ))
b = binary_search(arr,r)
if b == 1:
    print("Element Present")
else:
    print("Element Absent ")
    

