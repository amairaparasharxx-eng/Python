def tailsum(n, acc=0):
    if n==0:
        return acc
    return tailsum(n-1, acc+n)

input("Tail recursion - the last action is the recursive call with an accumalator. Press Enter")
print("     tailsum(4) = ", tailsum(4), " = 4 + 3 + 2 + 1")
print("     tailsum(5) = ", tailsum(5), " = 5 + 4 + 3 + 2 + 1")

n = int(input("Enter a number (try 3 or 6): "))
guess= input(f"What is the tailsum({str(n)}?)")
input("tailsum adds n to acc at each step - acc builds as n counts down. Press Enter. ")
print(f"     tailsum({str(n)}) = {tailsum(n)}   your guess: {guess}")