


def sum2(arr,num):
    for i in arr:
        for j in arr:
            if( i+j == num):
                return i,j
            else :
                continue
    return None
def array_i(n):
    arr = []
    for i in range(n):
        a = int(input("Enter Element :"))
        arr.append(a)
    return arr
n = int(input("Enter Array Size ..."))
arr = array_i(n)
r = int(input("Enter sum to be checked ...."))
print(sum2(arr,r))
