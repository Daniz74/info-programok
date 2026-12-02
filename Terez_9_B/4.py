a=int(input())
b=int(input())
c=int(input())
S=1
if a%7!=0 and a%2!=0 :
    S=S*a
if b%7!=0 and b%2!=0 :
    S=S*b
if c%7!=0 and c%2!=0 :
    S=S*c
print("a szorzat" , S)
