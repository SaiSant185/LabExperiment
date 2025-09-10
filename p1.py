num=121
ans=0
b=num
while num!=0:
    a=num%10
    ans=(ans*10)+a
    num=num//10
if b==num:
    print("palindrome")
else:
    print("not")