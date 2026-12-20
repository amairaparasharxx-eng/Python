input("Head tail - head is lst[0], tail is lst[1:], base case is []. Press Enter.")
print(f"     [10, 20, 30]   head: {[10,20,30][0]}   tail: {[10,20,30][1:]}")
print(f"     [5, 15 , 25]   head: {[5, 15 , 25][0]}   tail: {[5, 15 , 25][1:]}")

lst=[int(x) for x in input("Enter 3 numbers seperated by spaces: ").split()]
guess=input(f"What is the head of {lst}? ")
input("Head is lst[0]  tail is lst[1:]. Press Enter.")
print(f"     head: {lst[0]}     your guess: {guess}")