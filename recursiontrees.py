def paths(m,n):
    if m==1 or n==1:
        return 1
    return paths(m-1, n) +paths(m, n-1)

input("paths(m,n) counts routes throught m xn grid moving only right or down. press enter.")
print("paths(3,3) = ", paths(3,3))
print("paths(4,4) = ", paths(4,4))

n=int(input("enter grid size for both rows and columns: "))
guess=input(f"What is paths({n})? : ")
input("each call branches into two - move down or move right - thre tree grows fast. Press enter.")
print(f" paths({n},{n}) = {paths(n,n)}  guess: {guess}")