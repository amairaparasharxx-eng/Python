def readwholenumber(prompt):
    """Return a whole number 0 or more, or None when nothing (or bad text) is typed"""
    try:
        text=input(prompt).strip()
    except EOFError:
        return None
    if text=="":
        return None
    if not text.isdecimal() or len(text)>1000:
        print("Please type a whole number like 153 (digits only, at most 1000 of them)")
        return None
    return int(text)

def isarmstrong(n):
    """"Return (True or False, digit steps). One step = one digit taken off with % 10"""
    d=len(str(n))
    total=0
    steps=0
    temp=n
    while temp>0:
        digit=temp%10
        total+=digit**d
        temp//=10
        steps+=1
    return total==n, steps

    for n in [0, 1,9,10, 153, 154, 370, 371,407, 9474]:
        ok,steps=isarmstrong(n)
        if ok:
            print(f"{n:>5} is an armstrong number   digit steps = {steps}")
        else:
            print(f"{n:>5} is not an Armstrong number   digit steps = {steps}")
    print()
    n=readwholenumber("Type a whole number to check (Or press Enter to finish): ")
    if n is None:
        print("No number is checked.")
    else:
        ok,steps=isarmstrong(n)
        print(n,f"is an Armstrong number: {ok}  digit steps = {steps}")