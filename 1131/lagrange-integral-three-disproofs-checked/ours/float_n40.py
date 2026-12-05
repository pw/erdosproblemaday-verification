# float64 value of n(2-I) at X_40(5/4), for comparison with mpcheck.log (blind-read request)
exec(open('jac2.py').read().split('a=float')[0])
print(40, 'float64 n(2-I) =', '%.12f'%(40*(2-I_fast(nodes(40,1.25)))))
