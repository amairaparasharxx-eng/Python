def sumdown(n):
    if n==0:
        return 0
    return n + sumdown(n-1)

input("Stack Overflow - each call adds a frame to the stack limit 1000. Press Enter")
print(f"    sumdown(3) = {sumdown(3)}   uses 3 frames")
print(f"     sumdown(5) = {sumdown(5)}  uses 5 frames")

n= int(input("Enter a number (try 6 or 9): "))
input("sumdown(n) = n + (n-1) + ... + 1   uses n frames. Press Enter")
print(f"    sumdown({str(n)}) = {sumdown(n)}    frames used: {n}")
