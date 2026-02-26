import time
'''
print("Convert your base-10 input number to any of these number systems:")
print('1) Binary Number\n 2) Octal Number\n 3) Hexadecimal Number')
'''
def deci(y,x):
    s=str(x)
    r=len(s)-1
    for i in range(len(s)):
        res=0
        if s[r] in ["A","B","C","D","E","F"]:
            res+=(y**i)*int(ord(s[r])-55)
            print((y**i)*int(ord(s[r])-55))
        else:
            res+=((y**i)*int(s[r]))
            print((y**i)*int(s[r]))
        r-=1
    return(res)
ch=int(input("Enter your choice:"))
x=input("Enter a number to change format:")
res=""
s=x
if ch==1:#base-10-base-2   
    d=int(x)
    while d!=0:
        res+=str(d%2)
        d=d//2
    print(res[::-1])
elif ch==2:#base-10-base-8
    d=int(x)
    while d!=0:
         res+=str(d%8)
         d=d//8
    print(res[::-1])
elif ch==3:#base-10-base-16
    d=int(x)
    while d!=0:
        if d%16<10:
         res+=str(d%16)
         d=d//16
        elif d%16>=10:
            res+=chr(55+(d%16))
            d=d//16
    print(res[::-1])
elif ch==4:#base-2-base-10
    d=int(x)
    print(deci(2,d))
elif ch==5:#base-2-base-8
    pass
elif ch==6:#base-2-base-16
    pass
elif ch==7:#base-16-base-2
    pass
elif ch==8:#base-16-base-10
    print(deci(16,s))
elif ch==9:#base-16-base-8
    pass
elif ch==10:#base-8-base-2
    pass
elif ch==11:#base-8-base-10
    d=int(x)
    print(deci(8,d))
elif ch==12:#base-8-base-16
    pass
time.sleep(2)
