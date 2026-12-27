def hanoi(n):
    if n==0:
        return 0
    return 2*hanoi(n-1)+1

input("hanoi(n) counts the minimum moves to shift n disks from peg A to peg C. Press enter. ")
print("hanoi(1) = ",hanoi(1))
print("hanoi(2) = ", hanoi(2))

n=int(input("enter number of disks (try 3 or 4): "))
guess=input(f"What is hanoi({n})? : ")
input("hanoi(n) = 2 * hanoi(n-1) + 1 move the stack teice plus the big disk once. Press enter.")
print(f" hanoi({n}) = {hanoi(n)}    guess : {guess}")