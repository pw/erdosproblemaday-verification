# extra runs: LaVerdi K=2 cuts (control for apex-notch code), v4 ablations, constant conversion
import sys; sys.path.insert(0, '/home/exedev/MathDyad/subs-1211/K142/scripts')
from k142 import growth, apex_weights, C_of
mode = sys.argv[1]; Q = int(sys.argv[2])
lav = [(-2383/10000, 181/125), (-413/2000, 343/250), (-1249/10000, 5827/5000)]
v4 = [(-2383/10000, 579/400), (-1199/5000, 14513/10000), (-2371/10000, 2903/2000), (-259/1250, 3427/2500), (-1249/10000, 11647/10000)]
if mode == 'lav':
    W = apex_weights(*lav[-1], Q); r = growth(lav, Q, notch=W, iters=3000)
    print('LaVerdi K=2', Q, r[0], r[1], C_of(r[0]), flush=True)
if mode == 'v4none':
    r = growth(v4, Q, notch=None, iters=3000); print('v4 no notch', Q, r[0], r[1], C_of(r[0]), flush=True)
if mode == 'v4K2':   # K=2 ablations with v4 cuts: (cut0,cut1,cut4) and (cut0,cut3,cut4)
    W = apex_weights(*v4[-1], Q); r = growth([v4[0], v4[1], v4[4]], Q, notch=W, iters=3000)
    print('v4 cuts as K=2 (0,1,4)', Q, r[0], r[1], C_of(r[0]), flush=True)
    W2 = apex_weights(*v4[-1], Q); r2 = growth([v4[0], v4[3], v4[4]], Q, notch=W2, iters=3000)
    print('v4 cuts as K=2 (0,3,4)', Q, r2[0], r2[1], C_of(r2[0]), flush=True)
