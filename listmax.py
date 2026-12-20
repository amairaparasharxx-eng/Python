def listmax(lst):
    if len(lst)==1:
        return lst[0]
    rest = listmax(lst[1:])
    return lst[0] if lst[0]> rest else rest

input("Recursive max - compare head to max of tail. Press Enter. ")
print("     listmax([3,7,2]) = ", listmax([3,7,2]))
print("     listmax([8,1,5]) = ", listmax([8,1,5]))

n= int(input("Enter a number (try 6 or 15): "))
lst=[n, 4, 9, 2]
guess=input(f"What is the largest in {lst}?")
print(f"     largest: {listmax(lst)}     your guess: {guess}")