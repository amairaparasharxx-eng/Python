def sumdown(n):
    if n==0:
        return 0
    return n + sumdown(n-1)

input("Recursion - a function calls itself until a base case stops it. Press Enter")
print("     sumdown(3) = 3 + 2 + 1 + 0 = ", sumdown(3))
print("     sumdown(4) = 4 + 3 + 2 + 1 + 0 = ", sumdown(4))

n=int(input("Enter a number (try 5 or 6): "))
guess=input("What is sumdown(n - 1) until n reaches 0. Press Enter ")
print(f"    sumdown({str(n)}) = {sumdown(n)}    your guess: {guess}")