n=int(input())
S=0
for oszto in range(2, n/2+1):
    if n%oszto==0:
        S=False

if(S==True):
    print("a szam prim")
else:
    print("a szam nem prim")