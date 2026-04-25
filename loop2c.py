import math
x=eval(input("enter a number"))
sum=0
for i in range(1,6):
    sum=sum+math.pow(x,i)
print("sum=",sum)    
