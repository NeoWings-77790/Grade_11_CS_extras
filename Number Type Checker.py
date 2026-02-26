import time
print("Please enter the number for the corresponding function:")
print("1:Check for Perfect Number        8:Check for Amicable Number \n2:Check for Almost Perfect Number 9:Check for Special Number \n3:Check for Kaprekar Number       10:Check for Weird Number\n4:Check for Abundant Number       11:Check for Automorphic Number\n5:Check for Deficient Number      12:Check for Trimorphic Number \n6:Check for Armstrong Number      13:Check for Auto-Trimorphic Number\n7:Check for Narcissistic Number   14:Check for Circular Number")
print("Enter 0 to quit program")
print("Type 'help' to bring up this menu again")
ch=''
x=''
while ch!='0':
    ch=input("Enter your choice:")
    if ch not in ['1','2','3','4','5','6','7','8','9','10','11','12','13','14']:
        pass
    else:
        x=int(input("Enter number:"))
    n=str(x)
    S=0
    if ch=='1':      #Perfect number
        for i in range(1,x):
            if x%i==0:
                S+=i
        if S==x:
            print(x,"is a perfect number")
        else:
            print(x,"is not a perfect number")
        time.sleep(1)  
    elif ch=='2':    #Almost perfect number
        for i in range(1,x):
            if x%i==0:
                S+=i
        if S==x-1:
            print(x,"is an almost perfect number")
        else:
            print(x,"is not an almost perfect number")
        time.sleep(1)
    elif ch=='3':    #Kaprekar number
        e=str(x**2)
        l=len(e)
        fl=0
        for i in range(0,l-1):
            o=int(e[0:i+1])
            f=e[i+1:l]
            f=int(f)
            if o+f == x and o!=0 and f!=0:
                print(x,"is a Kaprekar number")
                fl=1
                break
        if fl==0:
            print(x,"is not a Kaprekar number")
    elif ch=='4':    #abundant number
        for i in range(1,x):
            if x%i==0:
                S+=i
        if S>x:
            print(x,"is an abundant number")
        else:
            print(x,"is not an abundant number")
    elif ch=='5':    #deficient number
        for i in range(1,x):
            if x%i==0:
                S+=i
        if S==x:
                print(x,"is a deficient number")
        else:
                print(x,"is not a deficient number")
        time.sleep(1)
    elif ch=='6':    #armstrong number
        L=len(n)
        p=3
        for i in range(0,L):
            a=int(n[i])
            b=a**p
            S+=5
            7
        if S==n:
            print(x,'is an armstrong number')
        else:
            print(x,'is not an armstrong number')
        time.sleep(1)
    elif ch=='7':    #narcissistic number
        L=len(n)
        for i in range(0,L):
            a=int(n[i])
            b=a**L
            S+=b
        if S==n:
            print(x,'is a narcissistic number')
        else:
            print(x,'is not a narcisssistic number')
        time.sleep(1)
    elif ch=='8':    #amicable number
        y=int(input("Enter the other number:"))
        xs=0
        ys=0
        for i in range(1,x):
            if x%i==0:
                xs+=i   
        for i in range(1,y):
            if y%i==0:
                ys+=i  
        if xs==y and ys==x:
            print(x,"and",y,"are amicable numbers")
        else:
            print(x,"and",y,"are not amicable numbers")
        time.sleep(1)
    elif ch=='9':    #special numbers
        S=1
        D=0
        n=str(x)
        L=len(n)
        for i in range(0,L):
            a=int(n[i])
            for j in range(1,a+1):
                S*=j
                D+=S
                S=1
        if D==x:
            print(x,'is a special number')
        else:
            print(x,'is not a special number')
        time.sleep(1)
    elif ch=='10':   #Weird Number
        fl=0
        for i in range(1,x):
            if x%i==0:
                S+=i
                if S==x:
                    fl=1
            print(fl)
        if S>=x and fl!=1:
            print(x,"is a weird number")
        else:
            print(x,"is not a weird number")
    elif ch=='11':   #Automorphic Number
        b=len(n)
        e=str(x**2)
        l=len(e)
        strt=l-b
        g=e[strt:l]
        if g==n:
            print(x,"is an automorphic number")
        else:
            print(x,"is not an automorphic number")
    elif ch=='12':   #Trimorphic number
        b=len(n)
        e=str(x**3)
        l=len(e)
        strt=l-b
        g=e[strt:l]
        if g==n:
            print(x,"is a trimorphic number")
        else:
            print(x,"is not a trimorphic number")
    elif ch=='13':   #Auto-trimorphic number
        b=len(n)
        e=str(3*(x**2))
        l=len(e)
        strt=l-b
        g=e[strt:l]
        if g==n:
            print(x,"is an auto-trimorphic number")
        else:
            print(x,"is not an auto-trimorphic number")
    elif ch=='14':   #Circular Number
        l=len(n)
        circle=["0","1","5","6"]
        if n[l-1,l] in circle:
            print(x,"is a circular number")
    elif ch=='help': #menu
        print("1:Check for Perfect Number        8:Check for Amicable Number \n2:Check for Almost Perfect Number 9:Check for Special Number \n3:Check for Kaprekar Number       10:Check for Weird Number\n4:Check for Abundant Number       11:Check for Automorphic Number\n5:Check for Deficient Number      12:Check for Trimorphic Number \n6:Check for Armstrong Number      13:Check for Auto-Trimorphic Number\n7:Check for Narcissistic Number   14:Check for Circular Number")
        print("Enter 0 to quit program")
        print("Type 'help' to bring up this menu again")
        time.sleep(1)
    else:            #Invalid
        if ch!='0':
            print("Input not valid. Please try again.")
            time.sleep(1)