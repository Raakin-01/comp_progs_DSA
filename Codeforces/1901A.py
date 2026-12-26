t=int(input())
for i in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    max=a[0]
    for i in range(1,len(a)):
        d=a[i]-a[i-1]
        if max<d:
            max=d
    f_d=2 * (x - a[-1])
    if max<f_d:
        max=f_d
    print(max)
