def countparen(n, l=0,r=0):
    if l==n and r==n:
        return 1
    total =0
    if l>r:
        total += countparen(n,l,r+1)
    if l<n:
        total += countparen(n,l+1,r)
    return total

input("countparen counts every valid {} sequence - returns 1 at each valid end. press enter.")    
print(" countparen(1) = ", countparen(1))
print(" countparen(2) = ", countparen(2))

n=int(input("enter number of pairs (try 3 or 4):"))
guess=input(f"What is countparen({n})? : ")
input("l>r closes l<n open = adds 1 at every valid ending. Press enter.")
print(f" countparen({n}) = {countparen(n)}   your guess: {guess}")