a=int(input())
b=int(input())
c=int(input())
d=int(input())
S=0
if a%5==0 or a%3==0 :
    S=S+1
if b%5==0 or b%3==0 :
    S=S+1
if c%5==0 or c%3==0 :
    S=S+1
if d%5==0  or d%3==0 :
    S=S+1
print(S)