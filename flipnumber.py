def flipnumber(num):
    if num//10==0:
        return num
    last= num %10
    rest= flipnumber(num//10)
    return last*pow(10,len(str(rest)))+ rest

input("flipnumber peels lasy digit with % 10 then recurses on // 10. Press Enter")
print(" flipnumber(123) = ", flipnumber(123))
print(" flipnumber(456) = ", flipnumber(456))

n=int(input("Enter a number(try 789 or 1234) : "))
guess=input(f"What is flip number({n})? : ")
input("flipnumber peels last digit and places it at the front each step. Press Enter")
print(f" flipnumber({n}) = {flipnumber(n)}  your guess: {guess}")