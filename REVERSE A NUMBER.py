# ONLY POSITIVE
"""def revnumber():
    n=int(input("Enter a Number : "))
    if -10< n <10:
        print("The number can't be reversed")
    else:
        numstr=str(n)
        print("Reversed Number : ",int(numstr[::-1]))
revnumber()"""

# NEGATIVE NUMBER HANDLING
def revnumber():
    n = int(input("Enter a Number : "))
    
    if -10 < n < 10:
        print("The number can't be reversed")
    elif n < 0:
        numstr = str(abs(n))
        print("Reversed Number : ", -int(numstr[::-1]))
    else:
        numstr = str(n)
        print("Reversed Number : ", int(numstr[::-1]))

revnumber()
