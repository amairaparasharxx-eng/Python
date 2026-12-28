def flipnumber(num):
    if num//10==0:
        return num
    last= num %10
    rest= flipnumber(num//10)
    return last*pow(10,len(str(rest)))+ rest

def flipname(s):
    if len(s)==1:
        return s
    return flipname(s[1:])+s[0]

def ispower4(n):
    if n<=0:
        return False
    if n==1:
        return True
    if n%4==0:
        return ispower4(n//4)
    return False

print(" flipnumber(908) = ", flipnumber(908))
print(" flipnumber(54) = ", flipnumber(54))

print(" flipname('Aditya') = ", flipname("aditya"))
print(" flipname('Aaradhya') = ", flipname('aaradhya'))

print(" ispower4(36) = ", ispower4(36))
print(" ispower4(63) = ", ispower4(63))