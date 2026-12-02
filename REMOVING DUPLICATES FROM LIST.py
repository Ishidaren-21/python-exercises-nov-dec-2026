# USING SET
"""mylist=[]
x=int(input("Enter Elements of List : "))
for i in range(x):
    n=int(input("Enter the Element : "))
    mylist.append(n)
print("Original List : ",mylist)

unique_list=list(set(mylist))
print("Unique List : ",unique_list)"""

# EXPLICIT CONDITION

mylist=[]
unique_list=[]
x=int(input("Enter Elements of List : "))
for i in range(x):
    n=int(input("Enter the Element : "))
    mylist.append(n)
    
for i in mylist:
    if i not in unique_list:
        unique_list.append(i)
        
print("Original List : ",mylist)
print("Unique List : ",unique_list)




        
        

