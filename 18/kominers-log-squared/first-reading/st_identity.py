# Check Salo-Torma count |B(A)| = |A| (eq. (count) in Kominers 2612.05754v1) by brute force.
# B(A) = vectors b such that some nonempty E subset A has exactly b_j choices at coordinate j
# after every length-(j-1) prefix occurring in E.
import itertools, random, sys
def realizable(A, b, prefix=()):
    # can the subtree of A below `prefix` realize b[len(prefix):]?
    j=len(prefix)
    if j==len(b): return True
    kids={a[j] for a in A if a[:j]==prefix}
    good=[c for c in kids if realizable(A,b,prefix+(c,))]
    return len(good)>=b[j]
def B(A, r, q):
    return [b for b in itertools.product(range(1,q+1),repeat=r) if realizable(A,b)]
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
bad=0; tests=0
for trial in range(400):
    r=random.randint(1,4); q=random.randint(2,4)
    allv=list(itertools.product(range(q),repeat=r))
    A=random.sample(allv, random.randint(1,len(allv)))
    tests+=1
    if len(B(A,r,q))!=len(A): bad+=1; print("MISMATCH",r,q,A)
print("tests",tests,"mismatches",bad)
# negative control: a WRONG definition (require b_j choices only at SOME prefix, not every) must disagree somewhere
def realizable_wrong(A,b,prefix=()):
    j=len(prefix)
    if j==len(b): return True
    kids={a[j] for a in A if a[:j]==prefix}
    return len(kids)>=b[j] and any(realizable_wrong(A,b,prefix+(c,)) for c in kids)
dis=0
for trial in range(400):
    r=random.randint(2,4); q=random.randint(2,4)
    allv=list(itertools.product(range(q),repeat=r))
    A=random.sample(allv, random.randint(1,len(allv)))
    n=sum(1 for b in itertools.product(range(1,q+1),repeat=r) if realizable_wrong(A,b))
    if n!=len(A): dis+=1
print("negative control (wrong definition) disagreements:",dis,"of 400")
