#olvassatok be egy szamot es irjatok ki a paratlanok osztoinak szorzatat
n=int(input())
S=1
for oszto in range(1, n):
    if oszto%2 == 0 and oszto%2!=0:
        S=S*oszto
print(S)