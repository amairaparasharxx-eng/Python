def reversenumber(n):
    """Reverse the digits of a whole number n (0 or more), Returns (reversed steps),"""
    reversednumber=0
    steps=0
    while n >0:
        digit=n%10
        n//=10
        reversednumber=reversednumber*10+digit
        steps+=1
    return reversednumber, steps

def palindrome(n):
    """True of n reads same as backwards. A negative number never does."""
    if n<0:
        return False
    return reversenumber(n)[0]==n

def report(number):
    if number<0:
        print(number, "is not a palindrome: the minus sign cannot be read backwards")
        return
    rev, steps = reversenumber(number)
    word="is" if palindrome(number) else "is not"
    print(number, "reversed is", rev, "after", steps, "digit step(s)", number, word, "a palindrome")

for number in [121, 12321, 120, 7, 0, -121]:
    report(number)

print()
try:
    text=input("Type a whole number to check(or just press enter to finish): ").strip()
except EOFError:
    text=""
if text=="":
    print("No number is typed: Demo only.")
else:
    try:
        report(int(text))
    except ValueError:
        print(repr(text), "is not a whole number. Type digits only, for example 1331.")
