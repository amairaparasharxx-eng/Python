def flipname(s):
    if len(s)==1:
        return s
    return flipname(s[1:])+s[0]

input("flipname recurses on s[1:] then attaches s[0] at the end. Press enter")
print(" flipname('Maya') = ", flipname("maya"))
print(" flipname('Code') = ", flipname('code'))

name=input("Enter a name (try 'Riya' or 'Dev'): ")
guess=input(f"What is flipname({name})? : ")
input("flipname(s) = flipname(s[1:])+s[0] first character lands last. Press enter")
print(f" flipname({name})= {flipname(name)}  your guess : {guess}")