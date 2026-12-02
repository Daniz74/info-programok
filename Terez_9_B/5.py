a=int(input())
b=int(input())
c=int(input())
S=0
if a%4==0 and a<10 :
    S=S+a
if b%4==0 and b<10 :
    S=S+b
if c%4==0 and c<10 :
    S=S+c
print(S)