# Seat C: own check of the C2 lower-bound witnesses (ordinary exponents of 2).
import sys
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])][1:]
def digs(v,k):
    out=[]
    for _ in range(k): v,r=divmod(v,3); out.append(r)
    return out
for W,L,first,offs,nxt in rows:
    W=int(W); L=int(L); first=int(first); offs=[int(x) for x in offs.split(',')]
    ok_span = max(offs) < W-1   # must fit in W-1 consecutive exponents too
    ok=all(max(digs(pow(2,first+o,3**L),L))<=1 for o in offs)
    nd=''.join(str(digs(pow(2,first+o,3**(L+1)),L+1)[L]) for o in offs)
    print(f"W={W} L={L} k={len(offs)} all-{L}-digits-in-01={ok} fits-in-W-1={ok_span} next-digits={nd} (claimed {nxt})")
# negative control: perturb one offset by +2 (same parity) -> should fail
W,L,first,offs,nxt=rows[3]; offs=[int(x) for x in offs.split(',')]; offs[2]+=2
print("negative control (offset tampered):", all(max(digs(pow(2,int(first)+o,3**int(L)),int(L)))<=1 for o in offs))
