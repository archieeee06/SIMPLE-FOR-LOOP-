import math
x=eval(input("Enter a number"))
sum=0
for i in range(1,6,2):
    sum=sum+math.pow(x,i)
print("sum=",sum)    
