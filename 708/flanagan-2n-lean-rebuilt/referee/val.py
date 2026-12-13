import random, itertools, subprocess, math
random.seed(7); bad=0
for trial in range(60):
    M=random.randint(4,14); n=random.randint(1,4); A=random.sample(range(2,M+1),min(n,M-1)); K=random.randint(0,5000)
    P=math.prod(A); W=list(range(K+1,K+M+1)); best=None
    for k in range(0,M+1):
        if any(math.prod(c)%P==0 for c in itertools.combinations(W,k)): best=k;break
    out=subprocess.run(["scripts/cover",str(M),"range",str(K),str(K+1)],input=f"{len(A)} "+" ".join(map(str,A)),capture_output=True,text=True).stdout
    r=int(out.split("worst min|B|=")[1].split()[0])
    if r!=best: bad+=1; print("MISMATCH",M,A,K,best,r)
print("validation mismatches:",bad,"of 60")
