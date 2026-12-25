#!/usr/bin/env python3
"""Independent 40-digit check of the certificate (NOT part of the proof).

Usage: crosscheck_mpmath.py CERTIFIER_OUTPUT [PROCESSES]

Nothing is shared with the certifier except the printed intervals it is tested
against.  Differences in method: unknowns are the raw amplitudes (u,v), not
sqrt(r)-weighted diagonalised channels; four solution vectors are integrated
and one 4 by 4 determinant is taken, with no compound matrices; the decaying
solutions start between r = 60 and r = 420 from the formal series at infinity; the matching
radius is 8; the root is found by the secant method, not by Rouche."""
import re
import sys
from multiprocessing import Pool
from mpmath import mp, mpf, mpc, sqrt, exp, fdot
mp.dps = 40
N, H0, RT, RM = 40, mpf(1)/2, 40, 8

def tail_b(d, M=26):
    """f ~ sum a_n r^(-2n); returns a and the coefficients b of f^2."""
    a = [mpf(1)]
    for n in range(1, M):
        s = a[n-1] * ((2*n-2)**2 - d*d)
        t = a + [mpf(0)]
        sq = [fdot((t[i], t[k-i]) for i in range(k+1)) for k in range(n+1)]
        s -= fdot((sq[k], t[n-k]) for k in range(n+1))
        a.append(s/2)
    b = [fdot((a[i], a[k-i]) for i in range(k+1)) for k in range(M)]
    return a, b

def rinv(r):
    q1 = [1/r]
    for _ in range(N): q1.append(-q1[-1]/r)
    q2 = [-(j+1)*q1[j+1] for j in range(N)]
    return q1, q2

def horner(c, h):
    s = c[-1]
    for x in reversed(c[:-1]): s = s*h + x
    return s

def dhorner(c, h):
    s = (len(c)-1)*c[-1]
    for j in range(len(c)-2, 0, -1): s = s*h + j*c[j]
    return s

def f_taylor(d, r, f, fp, var=None):
    """Taylor coefficients of f (and of df/dA) at r."""
    q1, q2 = rinv(r); F = [f, fp]; G = list(var) if var else None; sq = []
    for n in range(N-1):
        sq.append(fdot((F[i], F[n-i]) for i in range(n+1)))
        s = fdot((d*d*q2[n-i] + sq[n-i], F[i]) for i in range(n+1)) - F[n]
        s -= fdot(((i+1)*F[i+1], q1[n-i]) for i in range(n+1))
        if G:
            t = fdot((d*d*q2[n-i] + 3*sq[n-i], G[i]) for i in range(n+1)) - G[n]
            G.append((t - fdot(((i+1)*G[i+1], q1[n-i]) for i in range(n+1)))/((n+1)*(n+2)))
        F.append(s/((n+1)*(n+2)))
    return F, G, sq

def frob_f(d, A, M=130):
    """Power series of f at 0 in r, and its A-derivative by scaling Newton."""
    c = [mpf(0)]*M; c[d] = A
    for n in range(d+2, M, 2):
        cube = mpf(0)
        for i in range(d, n-2, 2):
            for j in range(d, n-2-i, 2):
                k = n-2-i-j
                if k >= d: cube += c[i]*c[j]*c[k]
        c[n] = (cube - c[n-2])/(n*n - d*d)
    return c

def grid():
    r, out = H0, [H0]
    while r < RT:
        r += mpf(1)/8 if r < 2 else mpf(1)/4 if r < 6 else mpf(1)/2
        out.append(r)
    return out

LADDER = (8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 23, 26, 30, 35, 40)

def profile(d, A, ladder=LADDER):
    """Newton's method for A with f matched to its tail at r = R.  The matching
    radius R is raised in small steps, because f(R) depends on A through a factor
    of size exp(sqrt(2) R) and a large step leaves the domain of convergence.
    A step that does not converge is an error."""
    a, _ = tail_b(d)
    A = mpf(A)
    for R in ladder:
        tol = mpf(10)**(-26 if R == RT else -12)
        for _ in range(12):
            e = mpf(10)**-30
            c, c2 = frob_f(d, A), frob_f(d, A*(1+e))
            y = (horner(c, H0), dhorner(c, H0))
            g = ((horner(c2, H0)-y[0])/(A*e), (dhorner(c2, H0)-y[1])/(A*e))
            G = grid(); store = []
            for r, r1 in zip(G, G[1:]):
                if r >= R: break
                F, V, sq = f_taylor(d, r, y[0], y[1], g)
                store.append((r, r1-r, sq)); h = r1-r
                y = (horner(F, h), dhorner(F, h)); g = (horner(V, h), dhorner(V, h))
            t = [x*mpf(R)**(-2*n) for n, x in enumerate(a)]
            t = sum(t[:min(range(len(t)), key=lambda n: abs(t[n]))])  # to the least term
            dA = (y[0]-t)/g[0]; A -= dA
            if abs(dA) < A*tol: break
        else:
            raise ArithmeticError('profile: no convergence at d=%d R=%d' % (d, R))
    return A, c, store

def w_step(lu, lv, om, r, h, sq, ys):
    """One Taylor step for the vectors (u,u',v,v') in ys."""
    q1, q2 = rinv(r); out = []
    for y in ys:
        U, V = [y[0], y[1]], [y[2], y[3]]
        for n in range(N-1):
            su = fdot((lu*lu*q2[n-i] + 2*sq[n-i], U[i]) for i in range(n+1)) - (1+om)*U[n]
            sv = fdot((lv*lv*q2[n-i] + 2*sq[n-i], V[i]) for i in range(n+1)) - (1-om)*V[n]
            su += fdot((sq[n-i], V[i]) for i in range(n+1)); sv += fdot((sq[n-i], U[i]) for i in range(n+1))
            su -= fdot(((i+1)*U[i+1], q1[n-i]) for i in range(n+1))
            sv -= fdot(((i+1)*V[i+1], q1[n-i]) for i in range(n+1))
            U.append(su/((n+1)*(n+2))); V.append(sv/((n+1)*(n+2)))
        out.append((U, V))
    return out

def ends(TV, h):
    return [[horner(U, h), dhorner(U, h), horner(V, h), dhorner(V, h)] for U, V in TV]

def regular(d, m, om, c):
    lu, lv, M = d+m, abs(d-m), 130
    f2 = [mpf(0)]*M
    for i in range(d, M, 2):
        for j in range(d, M-i, 2): f2[i+j] += c[i]*c[j]
    out = []
    for s in (0, 1):
        U, V = [mpc(0)]*M, [mpc(0)]*M
        if s: V[lv] = mpc(1)
        else: U[lu] = mpc(1)
        for n in range(2, M):
            cu = fdot((f2[n-2-i], 2*U[i]+V[i]) for i in range(n-1)) - (1+om)*U[n-2]
            cv = fdot((f2[n-2-i], 2*V[i]+U[i]) for i in range(n-1)) - (1-om)*V[n-2]
            if n > lv and n != lu: U[n] = cu/(n*n-lu*lu)
            if n > lv and n != lv: V[n] = cv/(n*n-lv*lv)
        out.append((U, V))
    ys = ends(out, H0)
    sc = [max(abs(x) for x in y) for y in ys]
    return [[x/k for x in y] for y, k in zip(ys, sc)]

def jost(d, m, om, lam, r, b):
    """Decaying solution from the formal series, truncated at its least term."""
    V0 = ((1-om, 1), (1, 1+om)); l2 = lam*lam; c = [[mpc(1), l2-(1-om)]]; al = c[0]
    nn = al[0]**2 + al[1]**2; L = ((d+m)**2, (d-m)**2)
    def rhs(n):
        o = []
        for i in (0, 1):
            s = 2*lam*(n-1)*c[n-1][i]
            if n >= 2: s -= ((n-2)*(n-1) + mpf(1)/4)*c[n-2][i] - L[i]*c[n-2][i]
            for j in range(1, n//2+1):
                if j < len(b): s += b[j]*(2*c[n-2*j][i] + c[n-2*j][1-i])
            o.append(s)
        return o
    tr = 2*l2 - 2                       # the other eigenvalue of l2 - V0
    for n in range(1, 48):
        R = rhs(n)
        c.append([x/tr for x in R])     # R is orthogonal to al by the choice below
        R1 = rhs(n+1); k = -(R1[0]*al[0] + R1[1]*al[1])/(2*lam*n*nn)
        c[n] = [x + k*y for x, y in zip(c[n], al)]
    best = min(range(4, 48), key=lambda n: (abs(c[n][0])+abs(c[n][1]))*r**(-n))
    out = []
    for i in (0, 1):
        w = sum(c[n][i]*r**(-n) for n in range(best)); wp = sum(-n*c[n][i]*r**(-n-1) for n in range(best))
        out += [w, wp + (lam - 1/(2*r))*w]
    return out, abs(c[best][0])*r**(-best)

def det4(a, b, c, e):
    """Laplace expansion.  mpmath's det() returns exactly 0 below a pivot
    tolerance, which would stall the secant method close to the root."""
    mi = lambda p, q, i, j: p[i]*q[j] - p[j]*q[i]
    return fdot([(mi(a, b, 0, 1), mi(c, e, 2, 3)), (-mi(a, b, 0, 2), mi(c, e, 1, 3)),
                 (mi(a, b, 0, 3), mi(c, e, 1, 2)), (mi(a, b, 1, 2), mi(c, e, 0, 3)),
                 (-mi(a, b, 1, 3), mi(c, e, 0, 2)), (mi(a, b, 2, 3), mi(c, e, 0, 1))])

def evans(d, m, om, prof, b, a):
    A, c, store = prof
    ys = regular(d, m, om, c)
    for r, h, sq in store:
        if r >= RM: break
        ys = ends(w_step(d+m, d-m, om, r, h, sq, ys), h)
    Q = sqrt(1+om*om); k = sqrt(Q-1); K = sqrt(Q+1)
    if (1j*k).real > 0: k = -k
    r = mpf(max(60, min(420, 2*int(20/abs(k)))))   # |k| r near 40
    S, e = jost(d, m, om, 1j*k, r, b); F, _ = jost(d, m, om, -K, r, b)
    while r > RT:
        h = mpf(-2); fr = sum(x*r**(-2*n) for n, x in enumerate(a)); fp = sum(-2*n*x*r**(-2*n-1) for n, x in enumerate(a))
        _, _, sq = f_taylor(d, r, fr, fp)
        S, F = ends(w_step(d+m, d-m, om, r, h, sq, (S, F)), h); r += h
        q = S[0]/F[0]; S = [x - q*y for x, y in zip(S, F)]; g = exp(mpf(-3)); F = [x*g for x in F]
    for r0, h, _ in reversed(store):
        if r0 < RM: break
        # recentre at the right end of the stored interval
        r = r0+h; y = right[r]
        _, _, sq = f_taylor(d, r, y[0], y[1])
        S, F = ends(w_step(d+m, d-m, om, r, -h, sq, (S, F)), -h); g = exp(-mpf(3)*h/2); F = [x*g for x in F]
        q = S[0]/F[0]; S = [x - q*y for x, y in zip(S, F)]
    return det4(ys[0], ys[1], S, F)

right = {}
def setup(d, A0, ladder=(RT,)):
    global right
    A, c, store = profile(d, A0, ladder); right = {}
    y = (horner(c, H0), dhorner(c, H0))
    for r, h, _ in store:
        F, _, _ = f_taylor(d, r, y[0], y[1]); y = (horner(F, h), dhorner(F, h)); right[r+h] = y
    return A, c, store

def mode_job(t):
    d, m, x, y, rad, A0 = t
    prof = setup(d, A0); a, b = tail_b(d); w0 = mpc(x, y); w1 = w0*(1+mpf(10)**-9)
    E0, E1 = evans(d, m, w0, prof, b, a), evans(d, m, w1, prof, b, a)
    for _ in range(9):
        if E1 == E0: break
        w2 = w1 - E1*(w1-w0)/(E1-E0); w0, E0, w1 = w1, E1, w2
        if abs(w1-w0) < mpf(10)**-22: break
        E1 = evans(d, m, w1, prof, b, a)
    dist = abs(w1 - mpc(x, y)); conv = abs(w1-w0) < mpf(10)**-20
    ok = conv and w1.imag > 0 and (dist <= rad if rad is not None else True)
    return ('mode', ok, 'd=%d m=%d omega = %s + %s i   %s' % (d, m, mp.nstr(w1.real, 20), mp.nstr(w1.imag, 16),
        'NOT CONVERGED' if not conv else 'inside certified disc, offset/radius = %s' % mp.nstr(dist/rad, 3) if rad is not None else '(no certified disc)'))

def index_job(t):
    d, m, pts, A0 = t
    prof = setup(d, A0); ys = [[x.real for x in y] for y in regular(d, m, mpf(0), prof[1])]
    z = []; W = lambda T, h: horner(T[0][0], h)*horner(T[1][1], h) - horner(T[1][0], h)*horner(T[0][1], h)
    for r, h, sq in prof[2]:
        if r >= 14: break
        T = w_step(d+m, d-m, mpf(0), r, h, sq, ys); g = [W(T, h*i/8) for i in range(9)]
        for i in range(8):
            if g[i]*g[i+1] < 0:
                lo, hi = h*i/8, h*(i+1)/8
                for _ in range(60):
                    mid = (lo+hi)/2
                    if W(T, lo)*W(T, mid) <= 0: hi = mid
                    else: lo = mid
                z.append(r+lo)
        ys = ends(T, h)
    ok = len(z) == len(pts) and all(q-mpf(1)/8 <= x <= q for x, q in zip(z, pts))
    return ('index', ok, 'd=%d m=%d conjugate points %s, certified upper ends %s' % (d, m, [mp.nstr(x, 15) for x in z], pts))

START = {2: 0.153, 3: 0.0262, 4: 0.00333}     # rounded values, not the certified ones

def amp_job(t):
    d, lo, hi = t
    A = profile(d, START[d])[0]
    return A, ('profile', lo <= A <= hi, 'd=%d A = %s in [%r, %r]' % (d, mp.nstr(A, 25), lo, hi))

def job(t): return {'i': index_job, 'm': mode_job}[t[0]](t[1])

if __name__ == '__main__':
    A, jobs, d, cur, idx = {}, [], None, None, {}
    for ln in open(sys.argv[1]):
        w = ln.split()
        if ln.startswith('---- degree'): d = int(w[2])
        elif ln.startswith('A_lo'): lo = float.fromhex(w[-1])
        elif ln.startswith('A_hi'): A[d] = (lo, float.fromhex(w[-1]))
        elif ln.startswith('INDEX'):
            m = int(re.search(r'm=(\d+)', ln).group(1)); idx[d, m] = []
        elif 'conjugate point below' in ln: idx[d, m].append(float.fromhex(w[-1]))
        elif ln.startswith('DISC'): m = int(re.search(r'm=(\d+)', ln).group(1))
        elif ln.startswith('omega* re'): x = float.fromhex(w[-1])
        elif ln.startswith('omega* im'): y = float.fromhex(w[-1])
        elif ln.startswith('omega* radius'): jobs.append(('m', (d, m, x, y, float.fromhex(w[-1]))))
    if 4 in A: jobs.append(('m', (4, 6, 0.1518736754, 3.309e-12, None)))
    jobs += [('i', (k[0], k[1], v)) for k, v in idx.items()]
    bad = 0
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as p:
        prof = p.map(amp_job, [(k,)+v for k, v in A.items()], 1)
        amp = dict(zip(A, (x[0] for x in prof)))    # the script's own amplitudes
        rows = p.map(job, [(k, t + (amp[t[0]],)) for k, t in jobs], 1) + [x[1] for x in prof]
        for kind, ok, msg in sorted(rows):
            bad += not ok; print('%-8s %-4s %s' % (kind, 'ok' if ok else 'BAD', msg), flush=True)
    print('%d checks, %d violations' % (len(rows), bad)); sys.exit(bool(bad))
