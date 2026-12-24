def ispower4(n):
    if n<=0:
        return False
    if n==1:
        return True
    if n%4==0:
        return ispower4(n//4)
    return False

input("ispower4 divides by 4 - n==1 returns True remainder returns Fals. Press enter")
print(" ispower4(16) = ", ispower4(16))
print(" ispower4(12) = ", ispower4(12))

n=int(input("Enter a number (try 64 or 48): "))
guess= input(f"What is ispower4({n})? : ")
input("ispower4 has two stops - n==1 is True remainder or n<=0 is False. Press enter.")
print(f" ispower4({n}) = {ispower4(n)}   your guess: {guess}")