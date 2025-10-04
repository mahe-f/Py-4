amount=int(input("Enter Your bank balance : "))
n1=amount//100     # // floor division
n2=(amount%100)//50   # %  mode
n3=((amount%100)%50)//10
print("100$ notes :" , n1)
print("50$ notes :" , n2)
print("10$ notes :" , n3)