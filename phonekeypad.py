keys = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6':'mno', '7':'pqrs', '8':'tuv', '9':'wxyz'}

def countcombos(digits):
    if len(digits)==0:
        return 1
    return len(keys[digits[0]])*countcombos(digits[1:])

input("countcombos multiplies letter choices at each digit - 3 letters per step. press enter.")
print(" countcombos('2') = ",countcombos('2'))
print(" countcombos('23') = ", countcombos('23'))

d=input("enter digits 2-9: ")
guess=input(f"What is countcombos({d})? : ")
input("countcombos = choices at digit 0 x countcombos of the rest. press enter")
print(f" countcombos({d}) = {countcombos(d)}    your guess : {guess}")