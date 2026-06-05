#to check leap year
year=int(input("enter year:"))
if (year%400==0):
    print(year,"leap year")
else:
    print(year,"not leap year")

#vowels or consonents
ch=input("enter charecter:")
ch=ch.lower()
if ch in "aeiou":
    print(ch," is vowel")

else :
    print(ch,"is consonent")

#to check divisible by 5 and 11
num=int(input("enter the number:"))
if (num%5==0)and(num%11==0):
    print(num,"is divisible by 5 and 11")
else:
    print(num,"is not divisible by 5 and 11")

#check voting eligibilty
age=int(input("enter the age:"))
if age>=18:
    print("person can vote")
else:
    print("person cannot vote")

#electricity bill
units=int(input("enter units consumed:"))
if units<100:
    bill= units*2.5
elif units<=200:
    bill= 100*2.5+(units-100)*4.5
else:
    bill=100*2.5+100*4.5+(units-200)*6
print("total bill",bill)


#pyramid
n=5
for i in range (1,n+1):
    for j in range(1,n-i+1):
        print("",end="")
    for j in range(1,2*i):
        print("*",end="")
    print()
