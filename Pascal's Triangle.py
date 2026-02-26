import time
def fact(x):
    s=1
    for i in range (1,x+1):
        s*=i
    return(s)
def combi(n,r):
    c=fact(n)/(fact(r)*fact(n-r))
    return(c)
num=int(input("Enter limit:"))
gn=1
g=((2*(num-1))+7)
for i in range(0,num+1):
    for j in range(g):
        print(end=" ")
    for k in range(0,i+1):
        print(int(combi(i,k)),end="  ")
    if i%4==0:
        gn+=1
    g-=gn
    print()
time.sleep(30)