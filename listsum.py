def listsum(lst):
    if lst ==[]:
        return 0
    return lst[0] + listsum(lst[1:])

input("Recursive sum - add head to sum of tail until empty. Press Enter.")
print("     listsum([1, 2, 3]) = ", listsum([1,2,3]))
print("     listsum([4, 5, 6]) = ", listsum([4, 5, 6]))

lst=[int(x) for x in input("Enter 4 numbers seperated by spaces: ").split()]
guess=input(f"What is the sum of {lst}? ")
input("listsum adds head to listsum(tail) until the ;ist is empty. Press Enter.")
print(f"     sum: {listsum(lst)}     your guess: {guess}")
