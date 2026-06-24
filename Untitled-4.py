n=int(input("Enter a number: "))
sum=0
for i in range(1,n+1):
    sum+=i
print("The sum of first",n,"natural numbers is:",sum)
fact=1
for i in range(1,n+1):
    fact*=i
print("The factorial of",n,"is:",fact)