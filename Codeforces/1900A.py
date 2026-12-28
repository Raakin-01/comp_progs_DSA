t=int(input())
for i in range(t):
    n=int(input())
    cell=input()
    emp=0
    blk=0
    cons=0
    ctr=0
    for i in range(len(cell)):
        if cell[i]==".":
            emp+=1
            cons+=1
            if cons >=3:
                ctr=2
                break
            ctr=emp



        elif cell[i]=="#":
            cons=0
    print(ctr)
